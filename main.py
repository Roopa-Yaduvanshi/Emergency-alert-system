from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas, crud
from database import engine, SessionLocal
from utils import send_email, send_sms

import models
from database import engine

models.Base.metadata.create_all(bind=engine)

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="🚨 Emergency Alert System API")

# Allow frontend to call backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # or ["http://127.0.0.1:5500"] if using Live Server
    allow_credentials=True,
    allow_methods=["*"],   # allow GET, POST, PUT, DELETE, etc.
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Contact APIs ---
@app.get("/contacts", response_model=list[schemas.ContactOut])
def get_contacts(db: Session = Depends(get_db)):
    return crud.get_contacts(db)


# --- Count selected contacts ---
@app.get("/contacts/selected-count")
def get_selected_count(db: Session = Depends(get_db)):
    count = db.query(models.Contact).filter(models.Contact.is_selected == True).count()
    return {"selected_count": count}


@app.post("/contacts", response_model=schemas.ContactOut)
def create_contact(contact: schemas.ContactCreate, db: Session = Depends(get_db)):
    return crud.create_contact(db, contact)

@app.put("/contacts/{contact_id}", response_model=schemas.ContactOut)
def update_contact(contact_id: int, contact: schemas.ContactUpdate, db: Session = Depends(get_db)):
    db_contact = crud.update_contact(db, contact_id, contact)
    if not db_contact:
        raise HTTPException(status_code=404, detail="Contact not found")
    return db_contact

@app.delete("/contacts/{contact_id}")
def delete_contact(contact_id: int, db: Session = Depends(get_db)):
    db_contact = crud.delete_contact(db, contact_id)
    if not db_contact:
        raise HTTPException(status_code=404, detail="Contact not found")
    return {"detail": "Contact deleted"}

# --- Message APIs ---
@app.get("/message", response_model=schemas.MessageOut | None)
def get_message(db: Session = Depends(get_db)):
    return crud.get_message(db)

@app.post("/message", response_model=schemas.MessageOut)
def save_message(message: schemas.MessageBase, db: Session = Depends(get_db)):
    return crud.save_message(db, message.message)

# --- 🚨 Alert API ---
# @app.post("/send-alert")
# def send_alert(contact_ids: list[int], db: Session = Depends(get_db)):
#     contacts = db.query(models.Contact).filter(models.Contact.id.in_(contact_ids)).all()
#     if not contacts:
#         raise HTTPException(status_code=404, detail="No contacts found")

#     latest_message = crud.get_message(db)
#     if not latest_message:
#         raise HTTPException(status_code=400, detail="No emergency message saved")

#     message_text = latest_message.message
#     subject = "🚨 Emergency Alert 🚨"

#     results = []
#     for c in contacts:
#         email_status = send_email(c.email, subject, message_text)
#         sms_status = send_sms(c.phone, message_text)
#         results.append({
#             "name": c.name,
#             "email": c.email,
#             "email_sent": email_status,
#             "phone": c.phone,
#             "sms_sent": sms_status
#         })

#     return {"detail": "Alerts processed", "results": results}


from fastapi import Body

@app.post("/send-alert")
def send_alert(
    contact_ids: list[int] = Body(...),
    latitude: float | None = Body(None),
    longitude: float | None = Body(None),
    db: Session = Depends(get_db)
):
    contacts = db.query(models.Contact).filter(
        models.Contact.id.in_(contact_ids),
        models.Contact.is_selected == True
    ).all()

    if not contacts:
        raise HTTPException(status_code=404, detail="No selected contacts found")

    latest_message = crud.get_message(db)
    if not latest_message:
        raise HTTPException(status_code=400, detail="No emergency message saved")

    message_text = latest_message.message

    if latitude is not None and longitude is not None:
        location_url = f"https://www.google.com/maps?q={latitude},{longitude}"
        message_text += f"\n\nLocation: {location_url}"

    results = []
    for c in contacts:
        email_status = send_email(c.email, "🚨 Emergency Alert 🚨", message_text)
        sms_status = send_sms(c.phone, message_text)
        results.append({
            "name": c.name,
            "email": c.email,
            "email_sent": email_status,
            "phone": c.phone,
            "sms_sent": sms_status
        })

    return {"detail": "Alerts processed", "results": results}

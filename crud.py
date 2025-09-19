from sqlalchemy.orm import Session
import models, schemas

# ---- Contact CRUD ----
def get_contacts(db: Session):
    return db.query(models.Contact).all()

def create_contact(db: Session, contact: schemas.ContactCreate):
    phone_number = contact.phone
    # ✅ Add +91 if missing
    if not phone_number.startswith('+'):
        phone_number = '+91' + phone_number

    db_contact = models.Contact(
        name=contact.name,
        phone=phone_number,   # store formatted number
        email=contact.email,
        relation=contact.relation,
        is_selected=contact.is_selected
    )

    db.add(db_contact)
    db.commit()
    db.refresh(db_contact)
    return db_contact


def update_contact(db: Session, contact_id: int, contact: schemas.ContactUpdate):
    db_contact = db.query(models.Contact).filter(models.Contact.id == contact_id).first()
    if db_contact:
        for field, value in contact.dict().items():
            setattr(db_contact, field, value)
        db.commit()
        db.refresh(db_contact)
    return db_contact

def delete_contact(db: Session, contact_id: int):
    db_contact = db.query(models.Contact).filter(models.Contact.id == contact_id).first()
    if db_contact:
        db.delete(db_contact)
        db.commit()
    return db_contact

# ---- Message CRUD ----
def get_message(db: Session):
    return db.query(models.EmergencyMessage).order_by(models.EmergencyMessage.id.desc()).first()

def save_message(db: Session, message: str):
    # Check if a message already exists
    db_message = db.query(models.EmergencyMessage).first()

    if db_message:
        # Update existing message
        db_message.message = message
    else:
        # Insert first message
        db_message = models.EmergencyMessage(message=message)
        db.add(db_message)

    db.commit()
    db.refresh(db_message)
    return db_message

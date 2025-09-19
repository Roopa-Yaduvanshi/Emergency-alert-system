from pydantic import BaseModel, EmailStr

class ContactBase(BaseModel):
    name: str
    phone: str
    email: EmailStr
    relation: str
    is_selected: bool = False   # ✅ new field


class ContactCreate(ContactBase):
    pass

class ContactUpdate(ContactBase):
    pass

class ContactOut(ContactBase):
    id: int
    class Config:
        orm_mode = True

class MessageBase(BaseModel):
    message: str

class MessageOut(MessageBase):
    id: int
    class Config:
        orm_mode = True

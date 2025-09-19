from sqlalchemy import Column, Integer, String, Boolean
from database import Base

class Contact(Base):
    __tablename__ = "contacts"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    phone = Column(String(20), nullable=False)
    email = Column(String(100), nullable=False)
    relation = Column(String(50), nullable=False)
    is_selected = Column(Boolean, default=False)  # ✅ new column


class EmergencyMessage(Base):
    __tablename__ = "emergency_messages"

    id = Column(Integer, primary_key=True, index=True)
    message = Column(String(500), nullable=False)

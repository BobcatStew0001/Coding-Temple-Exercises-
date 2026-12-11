
from sqlalchemy import create_engine, String, select,
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session,session
from sqlalchemy.exc import IntegrityError
from typing import Optional

engine = create_engine('sqlite:///contact.db', echo=False)

class Base(DeclarativeBase):
    pass

class Contact(Base):
    __tablename__ = 'contact'
    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(50), nullable=False)
    last_name: Mapped[str] = mapped_column(String(50), nullable=False)
    email: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    phone: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    favorite: Mapped[bool] = mapped_column(default=False)

Base.metadata.create_all(engine)

def add_contact(first_name, last_name, email, phone=None):
    with Session(engine) as session:
        contact = Contact(first_name=first_name, last_name=last_name, email=email, phone=phone)
        try:
            session.add(contact)
            session.commit()
        except IntegrityError:
                session.rollback()
                print(f"Email {contact.email} already exists")
                return None
        session.refresh(contact)
        return contact

def list_contacts():
    with Session(engine) as session:
        list_query = select(Contact).order_by(Contact.last_name)
        contact_list = session.scalars(list_query).all()
        return contact_list

def find_contact(email):
    with Session(engine) as session:
        find_query = select(Contact).where(Contact.email == email)
        find_contact_list = session.scalar(find_query)
        return find_contact_list

def update_phone(email, new_phone):
    with Session(engine) as session:
        phone_query = select(Contact).where(Contact.email == email)
        contact = session.scalar(phone_query)

        if contact is None:
            print(f"No Contact with email {email}")
            return None

        contact.phone = new_phone
        session.commit()
        session.refresh(contact)
        return contact

def toggle_favorite(email):
    with Session(engine) as session:
        toggle_query = select(Contact).where(Contact.email == email)
        contact = session.scalar(toggle_query)
        if contact is None:
            print(f"No Contact with email {email}")
            return None
        contact.favorite = not contact.favorite
        session.commit()
        session.refresh(contact)
        return contact

def delete_contact(email):
    with Session(engine) as session:
        delete_query = select(Contact).where(Contact.email == email)
        contact = session.scalar(delete_query)
        if contact is None:
            print(f"No Contact with email {email}")
            return None
        session.delete(contact)
        session.commit()
        return True
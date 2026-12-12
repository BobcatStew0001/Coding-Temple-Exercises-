
from sqlalchemy import create_engine, String, select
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

if __name__ == '__main__':
    add_contact('Zach', 'Brown', email='zach@email.com', phone='555-555-5555')
    add_contact('John', 'Doe', email='john@email.com', phone='555-555-5544')
    add_contact('Mary', 'Smith', email='mary@email.com', phone='555-445-5555')
    add_contact('Jane', 'Wilkes', email='jane@email.com', phone='555-555-3355')
    add_contact('Kevin', 'Smith', email='kevin@email.com', phone='555-555-6655')

print("===All Contacts===")

for contact in list_contacts():
    print(f"{contact.first_name} | {contact.last_name} | {contact.email} | {contact.phone}")

print("===Find Contacts===")
contact = find_contact(email='zach@email.com')
if contact:
    print(f"Found: {contact.first_name} | {contact.last_name}")

print('===Update Contacts===')
updated = update_phone(email='john@email.com', new_phone='555-555-6644')
if updated:
    print(f"Updated: {updated.first_name} | {updated.last_name} | {updated.phone}")

print("===Toggle Favorite===")
toggled = toggle_favorite(email='jane@email.com')
if toggled:
    print(f"Toggled: {toggled.first_name} | {toggled.last_name}")


deleted = delete_contact(email='kevin@email.com')

print("===New List of Contacts===")
for contact in list_contacts():
    print(f"{contact.first_name} | {contact.last_name}")
from sqlalchemy import create_engine, String, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session
from typing import Optional


engine = create_engine('sqlite:///product_catalog.db', echo=True)

class Base(DeclarativeBase):
    pass

class Category(Base):
    __tablename__ = "categories"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    description: Mapped[Optional[str]] = mapped_column(String(200))

class Product(Base):
    __tablename__ = "products"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    price: Mapped[float] = mapped_column(nullable=False)
    in_stock: Mapped[bool] = mapped_column(default=True)
    category_name: Mapped[str] = mapped_column(String(50))


Base.metadata.create_all(engine)

with Session(engine) as session:
    session.add_all([Category(name = "Books", description = "Books to read"),
        Category(name = "Office Supplies", description = "Things to use in the office"),
        Category(name = "Fashion", description = "The latest Fashion Trends"),])
    session.commit()

with Session(engine) as session:
    session.add_all([Product(name = "Pen", price = 5.99, in_stock = True, category_name = "Office Supplies"),
            Product(name = "Shirt", price = 49.99, in_stock = False, category_name = "Fashion"),
            Product(name = "Pants", price = 62.99, in_stock = True, category_name = "Fashion"),
            Product(name = "Dune", price = 17.99, in_stock = False, category_name = "Books"),
            Product(name = "Harry Potter", price = 75.99, in_stock = True, category_name = "Books"),
            Product(name = "Printer Paper", price = 9.99, in_stock = True, category_name = "Office Supplies"),
            Product(name = "Legal Pad", price = 4.99, in_stock = True, category_name = "Office Supplies"),])
    session.commit()

with Session(engine) as session:
    for category in session.scalars(select(Category)):
        print(category.name, category.description)

    for product in session.scalars(select(Product).where(Product.in_stock == True)):
        print(product.name, product.price, product.category_name)

    for product in session.scalars(select(Product).where(Product.price < 50.00)):
        print(product.name, product.price)
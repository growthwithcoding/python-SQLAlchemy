"""
Hands-On Assignment: Relational Databases with SQLAlchemy
Author: Austin Carlson | #growthwithcoding
Program: Coding Temple Software Engineer Boot Camp
Description: Practice creating and managing a relational database using Python and SQLAlchemy
"""

# Part 1: Setup
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship, Mapped, mapped_column
from typing import List

# Create engine and base
engine = create_engine('sqlite:///shop.db', echo=True)
Base = declarative_base()

# Part 2: Define Tables

class User(Base):
    """User table - stores user information"""
    __tablename__ = 'users'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    email: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    
    # Relationship: User can have many Orders
    orders: Mapped[List['Order']] = relationship('Order', back_populates='user', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f"<User(id={self.id}, name='{self.name}', email='{self.email}')>"


class Product(Base):
    """Product table - stores product information"""
    __tablename__ = 'products'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    price: Mapped[int] = mapped_column(Integer, nullable=False)
    
    # Relationship: Product can appear in many Orders
    orders: Mapped[List['Order']] = relationship('Order', back_populates='product')
    
    def __repr__(self):
        return f"<Product(id={self.id}, name='{self.name}', price=${self.price})>"


class Order(Base):
    """Order table - stores order information with relationships to users and products"""
    __tablename__ = 'orders'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey('users.id'), nullable=False)
    product_id: Mapped[int] = mapped_column(Integer, ForeignKey('products.id'), nullable=False)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    status: Mapped[bool] = mapped_column(Boolean, default=False)  # Bonus: shipped status (False = not shipped, True = shipped)
    
    # Relationships
    user: Mapped['User'] = relationship('User', back_populates='orders')
    product: Mapped['Product'] = relationship('Product', back_populates='orders')
    
    def __repr__(self):
        return f"<Order(id={self.id}, user_id={self.user_id}, product_id={self.product_id}, quantity={self.quantity}, shipped={self.status})>"


# Part 3: Create Tables
print("=" * 60)
print("Creating database tables...")
print("=" * 60)
Base.metadata.create_all(engine)
print("\nTables created successfully!\n")

# Create session
Session = sessionmaker(bind=engine)
session = Session()

# Part 4: Insert Data
print("=" * 60)
print("Inserting sample data...")
print("=" * 60)

# Add 2 users
user1 = User(name="Alice Johnson", email="alice@example.com")
user2 = User(name="Bob Smith", email="bob@example.com")

session.add(user1)
session.add(user2)
session.commit()
print("✓ Added 2 users")

# Add 3 products
product1 = Product(name="Laptop", price=1200)
product2 = Product(name="Mouse", price=25)
product3 = Product(name="Keyboard", price=75)

session.add_all([product1, product2, product3])
session.commit()
print("✓ Added 3 products")

# Add 4 orders with different quantities
order1 = Order(user_id=user1.id, product_id=product1.id, quantity=1, status=True)  # Shipped
order2 = Order(user_id=user1.id, product_id=product2.id, quantity=2, status=False)  # Not shipped
order3 = Order(user_id=user2.id, product_id=product3.id, quantity=1, status=True)  # Shipped
order4 = Order(user_id=user2.id, product_id=product1.id, quantity=1, status=False)  # Not shipped

session.add_all([order1, order2, order3, order4])
session.commit()
print("✓ Added 4 orders\n")

# Part 5: Queries

# Query 1: Retrieve all users
print("=" * 60)
print("Query 1: Retrieve all users")
print("=" * 60)
users = session.query(User).all()
for user in users:
    print(f"ID: {user.id} | Name: {user.name} | Email: {user.email}")
print()

# Query 2: Retrieve all products
print("=" * 60)
print("Query 2: Retrieve all products")
print("=" * 60)
products = session.query(Product).all()
for product in products:
    print(f"ID: {product.id} | Name: {product.name} | Price: ${product.price}")
print()

# Query 3: Retrieve all orders with user name, product name, and quantity
print("=" * 60)
print("Query 3: Retrieve all orders")
print("=" * 60)
orders = session.query(Order).all()
for order in orders:
    print(f"Order ID: {order.id} | User: {order.user.name} | Product: {order.product.name} | Quantity: {order.quantity} | Shipped: {order.status}")
print()

# Query 4: Update a product's price
print("=" * 60)
print("Query 4: Update product price")
print("=" * 60)
product_to_update = session.query(Product).filter_by(name="Mouse").first()
if product_to_update:
    old_price = product_to_update.price
    product_to_update.price = 30
    session.commit()
    print(f"✓ Updated '{product_to_update.name}' price from ${old_price} to ${product_to_update.price}\n")
else:
    print("Product not found\n")

# Query 5: Delete a user by ID
print("=" * 60)
print("Query 5: Delete a user")
print("=" * 60)
# Note: Due to cascade delete, this will also delete associated orders
user_to_delete = session.query(User).filter_by(id=1).first()
if user_to_delete:
    print(f"Deleting user: {user_to_delete.name} (ID: {user_to_delete.id})")
    session.delete(user_to_delete)
    session.commit()
    print("✓ User deleted successfully\n")

# Part 6: Bonus Queries

# Bonus Query 1: Query all orders that are not shipped
print("=" * 60)
print("Bonus Query 1: Orders not yet shipped")
print("=" * 60)
unshipped_orders = session.query(Order).filter_by(status=False).all()
for order in unshipped_orders:
    print(f"Order ID: {order.id} | User: {order.user.name} | Product: {order.product.name} | Quantity: {order.quantity}")
print()

# Bonus Query 2: Count total number of orders per user
print("=" * 60)
print("Bonus Query 2: Order count per user")
print("=" * 60)
from sqlalchemy import func

order_counts = session.query(
    User.name,
    func.count(Order.id).label('order_count')
).join(Order).group_by(User.id).all()

for name, count in order_counts:
    print(f"User: {name} | Total Orders: {count}")
print()

# Final verification: Show remaining users
print("=" * 60)
print("Final State: Remaining users in database")
print("=" * 60)
remaining_users = session.query(User).all()
for user in remaining_users:
    print(f"ID: {user.id} | Name: {user.name} | Email: {user.email}")

# Close session
session.close()
print("\n" + "=" * 60)
print("Assignment completed successfully!")
print("=" * 60)

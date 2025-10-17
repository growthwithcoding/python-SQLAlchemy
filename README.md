# SQLAlchemy

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0%2B-red?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-3-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-Educational-green?style=for-the-badge)
![Coding Temple](https://img.shields.io/badge/Coding_Temple-Software_Engineering-orange?style=for-the-badge)

## Description
A comprehensive guide and implementation examples for SQLAlchemy, Python's most popular SQL toolkit and Object-Relational Mapping (ORM) library. Created as part of the Coding Temple Software Engineer Boot Camp curriculum.

## Author
**Austin Carlson** | [#growthwithcoding](https://github.com/growthwithcoding)
- GitHub: [@growthwithcoding](https://github.com/growthwithcoding)
- Program: Coding Temple Software Engineer Boot Camp
- Repository: [python-SQLAlchemy](https://github.com/growthwithcoding/python-SQLAlchemy)

## Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)

## Overview
This repository contains practical examples and implementations of SQLAlchemy concepts, demonstrating how to effectively use this powerful ORM for database operations in Python applications.

## Features
- Database connection and session management
- Model definitions and relationships
- Query building and execution
- Transaction handling
- Advanced SQLAlchemy patterns
- Best practices for ORM usage

## Prerequisites
- Python 3.8 or higher
- Basic understanding of SQL
- Familiarity with object-oriented programming

## Installation

### Step 1: Clone the Repository
```bash
git clone https://github.com/growthwithcoding/object-oriented-python.git
cd SQLAlchemy
```

### Step 2: Install SQLAlchemy
**Required for this assignment:**
```bash
pip install SQLAlchemy
```

This will install SQLAlchemy 2.0+ which includes all necessary dependencies.

### Step 3: Verify Installation
```bash
python -c "import sqlalchemy; print(sqlalchemy.__version__)"
```

**Note:** SQLite comes bundled with Python, so no additional database driver installation is needed for this assignment.

### Optional: Additional Database Drivers
If you want to work with other databases in the future:
```bash
# For PostgreSQL
pip install psycopg2-binary

# For MySQL
pip install pymysql
```

## Usage

### Running the Shop Database Assignment

This project includes a complete hands-on assignment for learning SQLAlchemy with relational databases.

```bash
# Install SQLAlchemy if not already installed
pip install SQLAlchemy

# Run the shop database script
python shop_database.py
```

The `shop_database.py` script demonstrates:
- **Part 1**: Database setup and configuration
- **Part 2**: Table definitions (User, Product, Order) with relationships
- **Part 3**: Table creation in SQLite database
- **Part 4**: Inserting sample data (users, products, orders)
- **Part 5**: CRUD operations:
  - Retrieve all users
  - Retrieve all products
  - Retrieve orders with joined data
  - Update product prices
  - Delete users (with cascade)
- **Part 6**: Bonus queries:
  - Filter unshipped orders
  - Count orders per user
  - Advanced aggregations

### What You'll Learn
- Setting up database connections
- Creating and managing models with relationships
- Performing CRUD operations
- Working with one-to-many relationships
- Executing complex queries with joins and aggregations

## Project Structure
```
SQLAlchemy/
├── README.md              # Project documentation
├── shop_database.py       # Complete hands-on assignment with all parts
├── shop.db                # SQLite database (created after running script)
├── examples/              # Additional example scripts (future)
├── models/                # Reusable model definitions (future)
└── tests/                 # Unit tests (future)
```

## Assignment Details

### Complete Requirements Checklist

**✅ Part 1: Setup**
- Imports all required modules: `create_engine`, `Column`, `Integer`, `String`, `ForeignKey`, `Boolean`
- Imports: `declarative_base`, `sessionmaker`, `relationship`
- Creates engine with SQLite database (`sqlite:///shop.db`)
- Creates Base using `declarative_base()`
- Creates Session and session instance

**✅ Part 2: Define Tables**
- **User Table**: `id` (primary key), `name` (string), `email` (string, unique)
- **Product Table**: `id` (primary key), `name` (string), `price` (integer)
- **Order Table**: `id` (primary key), `user_id` (foreign key → User.id), `product_id` (foreign key → Product.id), `quantity` (integer)
- **Relationships**: User → Orders (one-to-many), Product → Orders (one-to-many)
- Uses `relationship()` for bidirectional relationships

**✅ Part 3: Create Tables**
- Uses `Base.metadata.create_all(engine)` to create all tables in SQLite database

**✅ Part 4: Insert Data**
- Inserts 2 users (Alice Johnson, Bob Smith)
- Inserts 3 products (Laptop, Mouse, Keyboard)
- Inserts 4 orders with different quantities
- Uses `session.add()` and `session.commit()` properly

**✅ Part 5: Queries**
1. Retrieves and prints all users with their information
2. Retrieves and prints all products with name and price
3. Retrieves and prints all orders showing user's name, product name, and quantity
4. Updates a product's price (Mouse: $25 → $30)
5. Deletes a user by ID (deletes Alice with ID=1)

**✅ Part 6: Bonus (Optional)**
- Adds `status` column to Order table (Boolean for shipped/not shipped)
- Queries all orders that are not shipped
- Counts total number of orders per user using aggregation

### Database Schema
The assignment implements a simple e-commerce database with three tables:

**User Table**
- `id` (Primary Key)
- `name` (String)
- `email` (String, Unique)
- Relationship: One-to-Many with Orders

**Product Table**
- `id` (Primary Key)
- `name` (String)
- `price` (Integer)
- Relationship: One-to-Many with Orders

**Order Table**
- `id` (Primary Key)
- `user_id` (Foreign Key → User)
- `product_id` (Foreign Key → Product)
- `quantity` (Integer)
- `status` (Boolean - shipped/not shipped)
- Relationships: Many-to-One with User and Product

## Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

## License
This project is created by **Austin Carlson** ([#growthwithcoding](https://github.com/growthwithcoding)) as part of the **Coding Temple Software Engineer Boot Camp** educational curriculum.

### Educational Use
This project is intended for educational purposes as part of software engineering training. Feel free to use this code for learning and reference.

---

**Note**: This is an educational project focused on learning and demonstrating SQLAlchemy capabilities through hands-on practice.

**Author**: Austin Carlson | #growthwithcoding  
**Program**: Coding Temple Software Engineer Boot Camp  
**Last Updated**: October 2025

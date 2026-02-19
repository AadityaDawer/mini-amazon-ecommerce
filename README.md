# Mini Amazon - Console Based E-Commerce System

## Project Overview

Mini Amazon is a console-based e-commerce system developed in Python.  
The application allows users to register, log in, browse products, add items to a cart, complete checkout, and view order history.

This project demonstrates modular programming, file handling, JSON data persistence, and basic system design.

---

## How to Run the Program

1. Open Terminal
2. Navigate to the project folder:

   cd MINI_AMAZON

3. Run the program using:

   python3 main.py

4. Follow the on-screen menu options.

---

## Features Implemented

- User Registration (with password validation)
- User Login Authentication
- Product Browsing
- Product Search (case-insensitive)
- Add to Cart
- View Cart with total calculation
- Checkout System
- Order ID generation
- Order History viewing
- Stock deduction after purchase
- Persistent data storage using JSON files
- Modular multi-file structure

---

## How Data is Stored

All application data is stored using JSON files located inside the `Json` folder.

Files used:

- users.json → Stores registered users
- products.json → Stores available products and stock
- carts.json → Stores user cart data
- orders.json → Stores completed orders and history

Data persists even after restarting the program.

---

## Project Structure

- main.py → Entry point and menu system
- users.py → Registration and login logic
- products.py → Product browsing and search
- cart.py → Cart management
- orders.py → Checkout and order history
- storage.py → JSON file handling
- Json/ → Data storage folder

---

## Known Limitations

- Passwords are stored in plain text (no hashing implemented)
- No graphical user interface (console-based only)
- No admin panel for adding products dynamically
- Limited input validation
- No payment gateway integration

---

## Author

Developed as part of a Programming Project submission.

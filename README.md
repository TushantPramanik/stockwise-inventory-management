# StockWise – Inventory Management System

**StockWise** is a simple, menu-driven Inventory Management System developed using Python. It helps users manage products, monitor stock quantities, update inventory, and maintain a record of stock operations.

The project is built to practise fundamental Python programming concepts, particularly **Lists and Stacks**, through a practical real-world application.

## Features

- **Add Product:** Add new products with a unique Product ID, name, quantity, and price.
- **Update Stock:** Increase or decrease the available quantity of existing products.
- **Search Product:** Find products using their Product ID.
- **Display Inventory:** View all available products and their details.
- **Undo Last Stock Update:** Reverse the most recent stock operation using the Stack (LIFO) concept.
- **Stock Update History:** View previous stock operations.
- **Automatic Low Stock Alert:** Get notified when a product's quantity reaches the minimum stock level.
- **Out of Stock Alert:** Get an alert when a product's available quantity becomes zero.

## Technologies Used

- Python 3
- Python Lists
- Stack (LIFO – Last In, First Out)
- Loops and Conditional Statements
- Functions
- Basic Input and Output Operations

## Data Structures Used

### 1. List
Lists are used to store product information, including Product ID, product name, quantity, and price.

### 2. Stack
A Stack is used to maintain stock update operations. The `append()` and `pop()` methods implement the LIFO principle, allowing the system to undo the most recent stock update.

## How to Run

1. Clone this repository:

   ```bash
   git clone https://github.com/TushantPramanik/stockwise-inventory-management.git
   ```

2. Open the project folder:

   ```bash
   cd stockwise-inventory-management
   ```

3. Run the Python program:

   ```bash
   python main.py
   ```

**Requirement:** Python 3 must be installed on your device.

## Project Structure

```text
StockWise/
│
└── main.py
```

## Project Purpose

The main purpose of StockWise is to apply basic Python programming and data structure concepts to a practical inventory management problem.

This project is also a learning experience to improve problem-solving skills, logical thinking, and understanding of how Lists and Stacks work in real-world applications.

## Future Improvements

- Product deletion functionality.
- Better input validation and error handling.
- Sales and purchase tracking.
- Inventory reports.
- File-based data storage to preserve inventory after closing the program.
- Improved user interface.

## Authors

- **Tushant Pramanik**
- **Ayan Saha**
- **Chandan Das**
- **Arpan Panda**

---

*Built with Python as a hands-on project to explore programming fundamentals and data structures.*

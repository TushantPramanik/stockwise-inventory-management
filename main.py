import stockwise


# Helper functions for safe numeric input
def get_int_input(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a whole number.")


def get_float_input(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def show_product_alert(product):
    alert = stockwise.get_stock_alert(product)
    if alert != "":
        print("WARNING:", alert)


# Add Product Function
def add_product():
    product_id = input("Enter Product ID: ").strip()

    if product_id == "":
        print("Product ID cannot be empty!")
        return

    if stockwise.find_product(product_id) is not None:
        print("Product ID already exists!")
        return

    product_name = input("Enter Product Name: ").strip()
    quantity = get_int_input("Enter Quantity: ")
    price = get_float_input("Enter Price: ")

    success, message = stockwise.add_product(product_id, product_name, quantity, price)
    print("\n" + message)

    if success:
        product = stockwise.find_product(product_id)
        if product is not None:
            show_product_alert(product)


# Update Stock Function
def update_stock():
    product_id = input("Enter Product ID: ").strip()
    product = stockwise.find_product(product_id)

    if product is None:
        print("Product Not Found!")
        return

    print("\nProduct Found:", product[1])
    print("Available Stock:", product[2])

    print("\n1. Add Stock")
    print("2. Remove Stock")

    choice = get_int_input("Enter your choice: ")

    if choice == 1:
        operation = "ADD"
    elif choice == 2:
        operation = "REMOVE"
    else:
        print("Invalid Choice!")
        return

    quantity = get_int_input("Enter quantity: ")

    success, message, updated_product = stockwise.update_stock(product_id, operation, quantity)
    print("\n" + message)

    if updated_product is not None:
        print("Current Stock:", updated_product[2])
        if success:
            show_product_alert(updated_product)


# Search Product Function
def search_product():
    product_id = input("Enter Product ID to search: ").strip()
    product = stockwise.find_product(product_id)

    if product is not None:
        print("\n========== PRODUCT DETAILS ==========")
        print("Product ID:", product[0])
        print("Product Name:", product[1])
        print("Quantity:", product[2])
        print("Price:", product[3])
        print("Status:", stockwise.get_stock_status(product[2]))
        show_product_alert(product)
        return

    print("\nProduct Not Found!")


# Display Inventory Function
def display_inventory():
    products = stockwise.get_inventory()

    if len(products) == 0:
        print("\nInventory is Empty!")
        return

    print("\n========== INVENTORY ==========")

    for product in products:
        print("\nProduct ID:", product[0])
        print("Product Name:", product[1])
        print("Quantity:", product[2])
        print("Price:", product[3])
        print("Status:", stockwise.get_stock_status(product[2]))
        show_product_alert(product)
        print("-------------------------------")

    summary = stockwise.get_summary()
    print("\nTotal Products:", summary[0])
    print("Low Stock Products:", summary[2])
    print("Out of Stock Products:", summary[3])


# Undo Last Stock Update Function
def undo_stock_update():
    success, message, product = stockwise.undo_last_stock_update()
    print("\n" + message)

    if success and product is not None:
        print("Product:", product[1])
        print("Current Stock:", product[2])
        print("Status:", stockwise.get_stock_status(product[2]))
        show_product_alert(product)


# View Update History Function
def view_history():
    records = stockwise.get_history()

    if len(records) == 0:
        print("\nNo Stock Update History Available!")
        return

    print("\n========== STOCK UPDATE HISTORY ==========")

    for record in records:
        print("\nProduct ID:", record[0])
        print("Operation:", record[2])
        print("Quantity:", record[1])
        print("------------------------------------------")


# View Stock Alerts Function
def view_alerts():
    alerts = stockwise.get_all_alerts()

    if len(alerts) == 0:
        print("\nNo Stock Alerts! All products have sufficient stock.")
        return

    print("\n========== STOCK ALERTS ==========")

    for alert in alerts:
        print("-", alert)


# Main Menu
def main():
    db_ok, db_error = stockwise.initialize_database()
    if not db_ok:
        print("Error:", db_error)
        return

    while True:
        print("\n=================================")
        print("   INVENTORY MANAGEMENT SYSTEM")
        print("=================================")

        print("1. Add Product")
        print("2. Update Stock")
        print("3. Search Product")
        print("4. Display Inventory")
        print("5. Undo Last Stock Update")
        print("6. View Update History")
        print("7. View Stock Alerts")
        print("8. Exit")

        choice = get_int_input("\nEnter your choice: ")

        if choice == 1:
            add_product()

        elif choice == 2:
            update_stock()

        elif choice == 3:
            search_product()

        elif choice == 4:
            display_inventory()

        elif choice == 5:
            undo_stock_update()

        elif choice == 6:
            view_history()

        elif choice == 7:
            view_alerts()

        elif choice == 8:
            print("Exiting Inventory Management System...")
            break

        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main()

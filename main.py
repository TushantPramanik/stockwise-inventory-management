# Inventory list
inventory = []

history = []

# Add Product Function
def add_product():

    product_id = input("Enter Product ID: ")

    # Check duplicate product ID
    for product in inventory:
        if product[0] == product_id:
            print("Product ID already exists!")
            return

    product_name = input("Enter Product Name: ")
    quantity = int(input("Enter Quantity: "))
    price = float(input("Enter Price: "))

    # Store product as a list
    product = [product_id, product_name, quantity, price]

    inventory.append(product)

    print("\nProduct Added Successfully!")

# Update Stock Function
def update_stock():

    product_id = input("Enter Product ID: ")

    for product in inventory:

        if product[0] == product_id:

            print("\nProduct Found:", product[1])
            print("Available Stock:", product[2])

            print("\n1. Add Stock")
            print("2. Remove Stock")

            choice = int(input("Enter your choice: "))

            quantity = int(input("Enter quantity: "))

            if quantity <= 0:
                print("Enter a valid positive quantity!")
                return

            if choice == 1:

                product[2] = product[2] + quantity

                history.append([product_id,quantity,"ADD"])

                print("\nStock Added Successfully!")

            elif choice == 2:

                if quantity > product[2]:
                    print("Insufficient Stock!")

                else:
                    product[2] = product[2] - quantity

                    history.append([product_id,quantity,"REMOVE"])

                    print("\nStock Removed Successfully!")

            else:
                print("Invalid Choice!")

            print("Current Stock:", product[2])
            return

    print("Product Not Found!")

# Search Product Function
def search_product():

    product_id = input("Enter Product ID to search: ")

    for product in inventory:

        if product[0] == product_id:

            print("\n========== PRODUCT DETAILS ==========")

            print("Product ID:", product[0])
            print("Product Name:", product[1])
            print("Quantity:", product[2])
            print("Price:", product[3])

            return

    print("\nProduct Not Found!")

# Display Inventory Function
def display_inventory():

    if len(inventory) == 0:
        print("\nInventory is Empty!")
        return

    print("\n========== INVENTORY ==========")

    for product in inventory:

        print("\nProduct ID:", product[0])
        print("Product Name:", product[1])
        print("Quantity:", product[2])
        print("Price:", product[3])

        print("-------------------------------")

    print("\nTotal Products:", len(inventory))

# Undo Last Stock Update Function
def undo_stock_update():

    if len(history) == 0:
        print("\nNo Stock Updates to Undo!")
        return

    last_update = history.pop()

    product_id = last_update[0]
    quantity = last_update[1]
    operation = last_update[2]

    for product in inventory:

        if product[0] == product_id:

            if operation == "ADD":
                product[2] = product[2] - quantity

            elif operation == "REMOVE":
                product[2] = product[2] + quantity

            print("\nLast Stock Update Reversed!")
            print("Product:", product[1])
            print("Current Stock:", product[2])

            return

# View Update History Function
def view_history():

    if len(history) == 0:
        print("\nNo Stock Update History Available!")
        return

    print("\n========== STOCK UPDATE HISTORY ==========")

    for i in range(len(history) - 1, -1, -1):

        print("\nProduct ID:", history[i][0])
        print("Operation:", history[i][2])
        print("Quantity:", history[i][1])

        print("------------------------------------------")

# Main Menu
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
    print("7. Exit")

    choice = int(input("\nEnter your choice: "))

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
        print("Exiting Inventory Management System...")
        break

    else:
        print("Invalid Choice!")# Inventory list
inventory = []

history = []

# Add Product Function
def add_product():

    product_id = input("Enter Product ID: ")

    # Check duplicate product ID
    for product in inventory:
        if product[0] == product_id:
            print("Product ID already exists!")
            return

    product_name = input("Enter Product Name: ")
    quantity = int(input("Enter Quantity: "))
    price = float(input("Enter Price: "))

    # Store product as a list
    product = [product_id, product_name, quantity, price]

    inventory.append(product)

    print("\nProduct Added Successfully!")

# Update Stock Function
def update_stock():

    product_id = input("Enter Product ID: ")

    for product in inventory:

        if product[0] == product_id:

            print("\nProduct Found:", product[1])
            print("Available Stock:", product[2])

            print("\n1. Add Stock")
            print("2. Remove Stock")

            choice = int(input("Enter your choice: "))

            quantity = int(input("Enter quantity: "))

            if quantity <= 0:
                print("Enter a valid positive quantity!")
                return

            if choice == 1:

                product[2] = product[2] + quantity

                history.append([product_id,quantity,"ADD"])

                print("\nStock Added Successfully!")

            elif choice == 2:

                if quantity > product[2]:
                    print("Insufficient Stock!")

                else:
                    product[2] = product[2] - quantity

                    history.append([product_id,quantity,"REMOVE"])

                    print("\nStock Removed Successfully!")

            else:
                print("Invalid Choice!")

            print("Current Stock:", product[2])
            return

    print("Product Not Found!")

# Search Product Function
def search_product():

    product_id = input("Enter Product ID to search: ")

    for product in inventory:

        if product[0] == product_id:

            print("\n========== PRODUCT DETAILS ==========")

            print("Product ID:", product[0])
            print("Product Name:", product[1])
            print("Quantity:", product[2])
            print("Price:", product[3])

            return

    print("\nProduct Not Found!")

# Display Inventory Function
def display_inventory():

    if len(inventory) == 0:
        print("\nInventory is Empty!")
        return

    print("\n========== INVENTORY ==========")

    for product in inventory:

        print("\nProduct ID:", product[0])
        print("Product Name:", product[1])
        print("Quantity:", product[2])
        print("Price:", product[3])

        print("-------------------------------")

    print("\nTotal Products:", len(inventory))

# Undo Last Stock Update Function
def undo_stock_update():

    if len(history) == 0:
        print("\nNo Stock Updates to Undo!")
        return

    last_update = history.pop()

    product_id = last_update[0]
    quantity = last_update[1]
    operation = last_update[2]

    for product in inventory:

        if product[0] == product_id:

            if operation == "ADD":
                product[2] = product[2] - quantity

            elif operation == "REMOVE":
                product[2] = product[2] + quantity

            print("\nLast Stock Update Reversed!")
            print("Product:", product[1])
            print("Current Stock:", product[2])

            return

# View Update History Function
def view_history():

    if len(history) == 0:
        print("\nNo Stock Update History Available!")
        return

    print("\n========== STOCK UPDATE HISTORY ==========")

    for i in range(len(history)-1, -1, -1):

        print("\nProduct ID:", history[i][0])
        print("Operation:", history[i][2])
        print("Quantity:", history[i][1])

        print("------------------------------------------")

# Main Menu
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
    print("7. Exit")

    choice = int(input("\nEnter your choice: "))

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
        print("Exiting Inventory Management System...")
        break

    else:
        print("Invalid Choice!")
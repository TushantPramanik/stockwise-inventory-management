# StockWise - Shared Inventory Logic
# Uses only Python Lists, Stack (append/pop), functions, loops, and conditionals.

LOW_STOCK_LIMIT = 5

# Inventory list: each item is [product_id, product_name, quantity, price]
inventory = []

# Stock update history stack (LIFO): each item is [product_id, quantity, operation]
history = []


def get_stock_status(quantity):
    if quantity == 0:
        return "OUT OF STOCK"
    elif quantity <= LOW_STOCK_LIMIT:
        return "LOW STOCK"
    else:
        return "IN STOCK"


def get_stock_alert(product):
    quantity = product[2]

    if quantity == 0:
        return "OUT OF STOCK ALERT: " + product[1] + " (ID: " + product[0] + ") is out of stock!"
    elif quantity <= LOW_STOCK_LIMIT:
        return (
            "LOW STOCK ALERT: "
            + product[1]
            + " (ID: "
            + product[0]
            + ") has only "
            + str(quantity)
            + " unit(s) left!"
        )
    else:
        return ""


def find_product(product_id):
    clean_id = str(product_id).strip()

    for product in inventory:
        if product[0] == clean_id:
            return product

    return None


def search_products(query):
    clean_query = str(query).strip().lower()
    results = []

    if clean_query == "":
        return results

    for product in inventory:
        if clean_query in product[0].lower() or clean_query in product[1].lower():
            results.append(product)

    return results


def add_product(product_id, product_name, quantity, price):
    clean_id = str(product_id).strip()
    clean_name = str(product_name).strip()

    if clean_id == "":
        return False, "Product ID cannot be empty!"

    if clean_name == "":
        return False, "Product Name cannot be empty!"

    # Check duplicate product ID
    if find_product(clean_id) is not None:
        return False, "Product ID already exists!"

    if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity < 0:
        return False, "Quantity must be a whole number of 0 or more!"

    if isinstance(price, bool) or not isinstance(price, (int, float)) or price <= 0:
        return False, "Price must be a number greater than 0!"

    # Store product as a list
    product = [clean_id, clean_name, quantity, float(price)]
    inventory.append(product)

    return True, "Product Added Successfully!"


def update_stock(product_id, operation, quantity):
    clean_id = str(product_id).strip()
    clean_operation = str(operation).strip().upper()

    product = find_product(clean_id)

    if product is None:
        return False, "Product Not Found!", None

    if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity <= 0:
        return False, "Enter a valid positive whole number quantity!", product

    if clean_operation == "ADD":
        product[2] = product[2] + quantity
        history.append([product[0], quantity, "ADD"])
        return True, "Stock Added Successfully!", product

    elif clean_operation == "REMOVE":
        if quantity > product[2]:
            return False, "Insufficient Stock!", product

        product[2] = product[2] - quantity
        history.append([product[0], quantity, "REMOVE"])
        return True, "Stock Removed Successfully!", product

    else:
        return False, "Invalid Choice!", product


def get_inventory():
    return inventory


def undo_last_stock_update():
    if len(history) == 0:
        return False, "No Stock Updates to Undo!", None

    last_update = history.pop()

    product_id = last_update[0]
    quantity = last_update[1]
    operation = last_update[2]

    product = find_product(product_id)

    if product is None:
        history.append(last_update)
        return False, "Product for the last stock update was not found!", None

    if operation == "ADD":
        if product[2] - quantity < 0:
            history.append(last_update)
            return False, "Cannot undo: stock would become negative!", product
        product[2] = product[2] - quantity

    elif operation == "REMOVE":
        product[2] = product[2] + quantity

    else:
        history.append(last_update)
        return False, "Unknown stock operation in history!", product

    return True, "Last Stock Update Reversed!", product


def get_history():
    recent_history = []

    for i in range(len(history) - 1, -1, -1):
        recent_history.append(history[i])

    return recent_history


def get_low_stock_products():
    low_stock = []

    for product in inventory:
        if 0 < product[2] <= LOW_STOCK_LIMIT:
            low_stock.append(product)

    return low_stock


def get_out_of_stock_products():
    out_of_stock = []

    for product in inventory:
        if product[2] == 0:
            out_of_stock.append(product)

    return out_of_stock


def get_all_alerts():
    alerts = []

    for product in get_out_of_stock_products():
        alerts.append(get_stock_alert(product))

    for product in get_low_stock_products():
        alerts.append(get_stock_alert(product))

    return alerts


def get_summary():
    total_products = len(inventory)
    total_units = 0
    low_stock_count = 0
    out_of_stock_count = 0
    total_value = 0.0

    for product in inventory:
        quantity = product[2]
        price = product[3]

        total_units = total_units + quantity
        total_value = total_value + (quantity * price)

        if quantity == 0:
            out_of_stock_count = out_of_stock_count + 1
        elif quantity <= LOW_STOCK_LIMIT:
            low_stock_count = low_stock_count + 1

    return [total_products, total_units, low_stock_count, out_of_stock_count, total_value]

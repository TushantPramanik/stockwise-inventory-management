# StockWise - SQLite Persistence Layer
# Uses Python's built-in sqlite3 module. Keeps SQL strictly out of stockwise.py.

import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DB_PATH = os.path.join(BASE_DIR, "stockwise.db")
DB_PATH = os.environ.get("STOCKWISE_DB_PATH", "").strip() or DEFAULT_DB_PATH


def ensure_db_directory():
    db_dir = os.path.dirname(os.path.abspath(DB_PATH))
    if db_dir != "":
        os.makedirs(db_dir, exist_ok=True)


def get_connection():
    ensure_db_directory()
    conn = sqlite3.connect(DB_PATH, timeout=10)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    conn = None
    try:
        conn = get_connection()
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS products (
                product_id TEXT PRIMARY KEY,
                product_name TEXT NOT NULL,
                quantity INTEGER NOT NULL CHECK (quantity >= 0),
                price REAL NOT NULL CHECK (price > 0)
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS stock_history (
                history_id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_id TEXT NOT NULL,
                quantity INTEGER NOT NULL CHECK (quantity > 0),
                operation TEXT NOT NULL CHECK (operation IN ('ADD', 'REMOVE')),
                FOREIGN KEY (product_id) REFERENCES products(product_id) ON DELETE CASCADE
            )
            """
        )
        conn.commit()
        return True, ""
    except (OSError, sqlite3.Error):
        return False, "Database initialization failed. Please check server storage settings."
    finally:
        if conn is not None:
            conn.close()


def fetch_all_products():
    conn = None
    try:
        conn = get_connection()
        cursor = conn.execute(
            "SELECT product_id, product_name, quantity, price FROM products ORDER BY rowid ASC"
        )
        rows = cursor.fetchall()
        products = []
        for row in rows:
            products.append([row[0], row[1], int(row[2]), float(row[3])])
        return True, products, ""
    except (OSError, sqlite3.Error):
        return False, [], "Could not load products from the database."
    finally:
        if conn is not None:
            conn.close()


def fetch_all_history():
    conn = None
    try:
        conn = get_connection()
        cursor = conn.execute(
            "SELECT product_id, quantity, operation FROM stock_history ORDER BY history_id ASC"
        )
        rows = cursor.fetchall()
        entries = []
        for row in rows:
            entries.append([row[0], int(row[1]), row[2]])
        return True, entries, ""
    except (OSError, sqlite3.Error):
        return False, [], "Could not load stock history from the database."
    finally:
        if conn is not None:
            conn.close()


def insert_product(product_id, product_name, quantity, price):
    conn = None
    try:
        conn = get_connection()
        conn.execute(
            "INSERT INTO products (product_id, product_name, quantity, price) VALUES (?, ?, ?, ?)",
            (product_id, product_name, quantity, price),
        )
        conn.commit()
        return True, ""
    except sqlite3.IntegrityError:
        if conn is not None:
            conn.rollback()
        return False, "Product ID already exists!"
    except (OSError, sqlite3.Error):
        if conn is not None:
            conn.rollback()
        return False, "Unable to save product to the database."
    finally:
        if conn is not None:
            conn.close()


def record_stock_update(product_id, operation, quantity_change, new_quantity):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.execute(
            "UPDATE products SET quantity = ? WHERE product_id = ?",
            (new_quantity, product_id),
        )
        if cursor.rowcount == 0:
            conn.rollback()
            return False, "Product Not Found!"

        conn.execute(
            "INSERT INTO stock_history (product_id, quantity, operation) VALUES (?, ?, ?)",
            (product_id, quantity_change, operation),
        )
        conn.commit()
        return True, ""
    except (OSError, sqlite3.Error):
        if conn is not None:
            conn.rollback()
        return False, "Unable to save stock update to the database."
    finally:
        if conn is not None:
            conn.close()


def undo_last_stock_record(product_id, new_quantity, expected_quantity, expected_operation):
    conn = None
    try:
        conn = get_connection()
        cursor = conn.execute(
            """
            SELECT history_id, product_id, quantity, operation
            FROM stock_history
            ORDER BY history_id DESC
            LIMIT 1
            """
        )
        top_row = cursor.fetchone()

        if top_row is None:
            conn.rollback()
            return False, "No Stock Updates to Undo!"

        history_id, row_product_id, row_quantity, row_operation = top_row

        if (
            row_product_id != product_id
            or int(row_quantity) != expected_quantity
            or row_operation != expected_operation
        ):
            conn.rollback()
            return (
                False,
                "History changed in another session. Please restart or refresh the application before undoing.",
            )

        update_cursor = conn.execute(
            "UPDATE products SET quantity = ? WHERE product_id = ?",
            (new_quantity, product_id),
        )
        if update_cursor.rowcount == 0:
            conn.rollback()
            return False, "Product for the last stock update was not found!"

        conn.execute(
            "DELETE FROM stock_history WHERE history_id = ?",
            (history_id,),
        )
        conn.commit()
        return True, ""
    except (OSError, sqlite3.Error):
        if conn is not None:
            conn.rollback()
        return False, "Unable to undo stock update in the database."
    finally:
        if conn is not None:
            conn.close()

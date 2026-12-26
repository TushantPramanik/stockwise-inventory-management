import math
import os
from datetime import datetime

from flask import Flask, flash, redirect, render_template, request, url_for

import stockwise

IS_PRODUCTION = (
    os.environ.get("FLASK_ENV", "").strip().lower() == "production"
    or os.environ.get("RENDER", "").strip().lower() == "true"
)

secret_key = (
    os.environ.get("STOCKWISE_SECRET_KEY", "").strip()
    or os.environ.get("SECRET_KEY", "").strip()
)
if IS_PRODUCTION and not secret_key:
    raise RuntimeError(
        "STOCKWISE_SECRET_KEY environment variable must be set in production."
    )

app = Flask(__name__)
app.secret_key = secret_key or "stockwise-dev-secret-key"
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_SECURE"] = IS_PRODUCTION
app.config["MAX_CONTENT_LENGTH"] = 1 * 1024 * 1024

db_ready, db_init_error = stockwise.initialize_database()
if not db_ready:
    raise RuntimeError(db_init_error)


def build_history_rows(entries):
    rows = []

    for entry in entries:
        product = stockwise.find_product(entry[0])
        product_name = product[1] if product is not None else "Unknown Product"
        rows.append([entry[0], product_name, entry[2], entry[1]])

    return rows


@app.context_processor
def inject_layout_data():
    low_stock_products = stockwise.get_low_stock_products()
    out_of_stock_products = stockwise.get_out_of_stock_products()
    low_count = len(low_stock_products)
    out_count = len(out_of_stock_products)

    return {
        "current_date": datetime.now().strftime("%A, %d %B %Y"),
        "low_stock_limit": stockwise.LOW_STOCK_LIMIT,
        "sidebar_low_count": low_count,
        "sidebar_out_count": out_count,
        "sidebar_alert_count": low_count + out_count,
    }


@app.route("/", methods=["GET"])
def dashboard():
    summary = stockwise.get_summary()
    all_history = stockwise.get_history()
    recent_history = build_history_rows(all_history[:5])
    alerts = stockwise.get_all_alerts()
    undo_target = recent_history[0] if recent_history else None

    return render_template(
        "dashboard.html",
        active_page="dashboard",
        page_title="Dashboard",
        summary=summary,
        recent_history=recent_history,
        total_history_count=len(all_history),
        alerts=alerts,
        undo_target=undo_target,
        undo_next_page="dashboard",
    )


@app.route("/inventory", methods=["GET"])
def inventory_page():
    search_query = request.args.get("q", "").strip()
    status_filter = request.args.get("status", "").strip().upper()
    valid_statuses = ["IN STOCK", "LOW STOCK", "OUT OF STOCK"]

    if status_filter not in valid_statuses:
        status_filter = ""

    if search_query != "":
        products = stockwise.search_products(search_query)
    else:
        products = stockwise.get_inventory()

    if status_filter != "":
        filtered_products = []
        for product in products:
            if stockwise.get_stock_status(product[2]) == status_filter:
                filtered_products.append(product)
        products = filtered_products

    total_inventory_count = len(stockwise.get_inventory())

    return render_template(
        "inventory.html",
        active_page="inventory",
        page_title="Inventory",
        products=products,
        total_inventory_count=total_inventory_count,
        search_query=search_query,
        status_filter=status_filter,
        get_stock_status=stockwise.get_stock_status,
        get_stock_alert=stockwise.get_stock_alert,
    )


@app.route("/add-product", methods=["GET", "POST"])
def add_product_page():
    form_values = ["", "", "", ""]

    if request.method == "POST":
        product_id = request.form.get("product_id", "").strip()
        product_name = request.form.get("product_name", "").strip()
        quantity_raw = request.form.get("quantity", "").strip()
        price_raw = request.form.get("price", "").strip()

        form_values = [product_id, product_name, quantity_raw, price_raw]

        if product_id == "":
            flash("Product ID cannot be empty!", "error")
            return (
                render_template(
                    "add_product.html",
                    active_page="add_product",
                    page_title="Add Product",
                    form_values=form_values,
                ),
                400,
            )

        if product_name == "":
            flash("Product Name cannot be empty!", "error")
            return (
                render_template(
                    "add_product.html",
                    active_page="add_product",
                    page_title="Add Product",
                    form_values=form_values,
                ),
                400,
            )

        try:
            quantity = int(quantity_raw)
        except ValueError:
            flash("Quantity must be a valid whole number!", "error")
            return (
                render_template(
                    "add_product.html",
                    active_page="add_product",
                    page_title="Add Product",
                    form_values=form_values,
                ),
                400,
            )

        try:
            price = float(price_raw)
            if not math.isfinite(price):
                raise ValueError("Non-finite price")
        except ValueError:
            flash("Price must be a valid number greater than 0!", "error")
            return (
                render_template(
                    "add_product.html",
                    active_page="add_product",
                    page_title="Add Product",
                    form_values=form_values,
                ),
                400,
            )

        success, message = stockwise.add_product(product_id, product_name, quantity, price)

        if not success:
            flash(message, "error")
            return (
                render_template(
                    "add_product.html",
                    active_page="add_product",
                    page_title="Add Product",
                    form_values=form_values,
                ),
                400,
            )

        flash(message, "success")

        added_product = stockwise.find_product(product_id)
        if added_product is not None:
            alert_message = stockwise.get_stock_alert(added_product)
            if alert_message != "":
                alert_category = "danger" if added_product[2] == 0 else "warning"
                flash(alert_message, alert_category)

        return redirect(url_for("inventory_page"))

    return render_template(
        "add_product.html",
        active_page="add_product",
        page_title="Add Product",
        form_values=form_values,
    )


@app.route("/update-stock", methods=["GET", "POST"])
def update_stock_page():
    products = stockwise.get_inventory()
    selected_id = request.args.get("product_id", "").strip()
    selected_operation = "ADD"
    quantity_raw = ""

    if request.method == "POST":
        selected_id = request.form.get("product_id", "").strip()
        selected_operation = request.form.get("operation", "ADD").strip().upper()
        quantity_raw = request.form.get("quantity", "").strip()

        if selected_id == "":
            flash("Please select a product!", "error")
            return (
                render_template(
                    "update_stock.html",
                    active_page="update_stock",
                    page_title="Update Stock",
                    products=products,
                    selected_id=selected_id,
                    selected_operation=selected_operation,
                    quantity_raw=quantity_raw,
                    get_stock_status=stockwise.get_stock_status,
                ),
                400,
            )

        if selected_operation not in ["ADD", "REMOVE"]:
            flash("Please choose Add Stock or Remove Stock!", "error")
            return (
                render_template(
                    "update_stock.html",
                    active_page="update_stock",
                    page_title="Update Stock",
                    products=products,
                    selected_id=selected_id,
                    selected_operation=selected_operation,
                    quantity_raw=quantity_raw,
                    get_stock_status=stockwise.get_stock_status,
                ),
                400,
            )

        try:
            quantity = int(quantity_raw)
        except ValueError:
            flash("Enter a valid positive whole number quantity!", "error")
            return (
                render_template(
                    "update_stock.html",
                    active_page="update_stock",
                    page_title="Update Stock",
                    products=products,
                    selected_id=selected_id,
                    selected_operation=selected_operation,
                    quantity_raw=quantity_raw,
                    get_stock_status=stockwise.get_stock_status,
                ),
                400,
            )

        success, message, updated_product = stockwise.update_stock(
            selected_id, selected_operation, quantity
        )

        if not success:
            flash(message, "error")
            return (
                render_template(
                    "update_stock.html",
                    active_page="update_stock",
                    page_title="Update Stock",
                    products=products,
                    selected_id=selected_id,
                    selected_operation=selected_operation,
                    quantity_raw=quantity_raw,
                    get_stock_status=stockwise.get_stock_status,
                ),
                400,
            )

        flash(
            message
            + " "
            + updated_product[1]
            + " now has "
            + str(updated_product[2])
            + " unit(s).",
            "success",
        )

        alert_message = stockwise.get_stock_alert(updated_product)
        if alert_message != "":
            alert_category = "danger" if updated_product[2] == 0 else "warning"
            flash(alert_message, alert_category)

        return redirect(url_for("inventory_page"))

    return render_template(
        "update_stock.html",
        active_page="update_stock",
        page_title="Update Stock",
        products=products,
        selected_id=selected_id,
        selected_operation=selected_operation,
        quantity_raw=quantity_raw,
        get_stock_status=stockwise.get_stock_status,
    )


@app.route("/alerts", methods=["GET"])
def alerts_page():
    out_of_stock_products = stockwise.get_out_of_stock_products()
    low_stock_products = stockwise.get_low_stock_products()
    total_inventory_count = len(stockwise.get_inventory())

    return render_template(
        "alerts.html",
        active_page="alerts",
        page_title="Stock Alerts",
        out_of_stock_products=out_of_stock_products,
        low_stock_products=low_stock_products,
        total_inventory_count=total_inventory_count,
        get_stock_status=stockwise.get_stock_status,
    )


@app.route("/history", methods=["GET"])
def history_page():
    history_entries = stockwise.get_history()
    history_rows = build_history_rows(history_entries)
    add_count = 0
    remove_count = 0

    for row in history_rows:
        if row[2] == "ADD":
            add_count = add_count + 1
        elif row[2] == "REMOVE":
            remove_count = remove_count + 1

    undo_target = history_rows[0] if history_rows else None

    return render_template(
        "history.html",
        active_page="history",
        page_title="Stock History",
        history_rows=history_rows,
        stack_size=len(history_rows),
        add_count=add_count,
        remove_count=remove_count,
        undo_target=undo_target,
        undo_next_page="history",
    )


@app.route("/undo", methods=["POST"])
def undo_stock_update_route():
    next_page = request.form.get("next_page", "history").strip().lower()
    target_endpoint = "dashboard" if next_page == "dashboard" else "history_page"

    success, message, product = stockwise.undo_last_stock_update()

    if not success:
        flash(message, "error")
        return redirect(url_for(target_endpoint))

    flash(
        message
        + " "
        + product[1]
        + " (ID: "
        + product[0]
        + ") is now at "
        + str(product[2])
        + " unit(s).",
        "success",
    )

    alert_message = stockwise.get_stock_alert(product)
    if alert_message != "":
        alert_category = "danger" if product[2] == 0 else "warning"
        flash(alert_message, alert_category)

    return redirect(url_for(target_endpoint))


@app.route("/health", methods=["GET"])
def health_check():
    return "OK", 200


@app.errorhandler(404)
def page_not_found(error):
    return (
        render_template(
            "404.html",
            active_page="",
            page_title="Page Not Found",
        ),
        404,
    )


@app.errorhandler(500)
def internal_server_error(error):
    return (
        render_template(
            "500.html",
            active_page="",
            page_title="Server Error",
        ),
        500,
    )


if __name__ == "__main__":
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "5000"))
    debug_default = "0" if IS_PRODUCTION else "1"
    debug_mode = os.environ.get("FLASK_DEBUG", debug_default).strip() == "1"
    app.run(host=host, port=port, debug=debug_mode)

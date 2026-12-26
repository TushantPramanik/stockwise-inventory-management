# StockWise – Inventory Management System

**StockWise** is a beginner-friendly Inventory Management System built with **Python Lists and a LIFO Stack**, available through both a **Flask web dashboard** and the original **terminal interface**.

Both interfaces share the exact same core inventory module ([stockwise.py](stockwise.py)), preserving fundamental Python data structures (`list`, `append()`, `pop()`), functions, loops, and conditional statements without unnecessary complexity.

---

## Features

### Web Application (Flask Dashboard)
- **Dashboard Analytics:** Live overview cards for **Total Products**, **Total Units**, **Low Stock Alerts**, **Out of Stock**, and **Estimated Inventory Value**, plus **Recent Activity** and **Stock Alerts** panels.
- **Product Inventory:** Responsive table displaying Product ID, Name, Available Quantity, Price, Stock Status badges (`IN STOCK`, `LOW STOCK`, `OUT OF STOCK`), and a Product Details modal.
- **Search & Status Filtering:** Case-insensitive search by Product ID or Product Name combined with status filter dropdown.
- **Add Product:** Server-validated form preventing empty fields, duplicate Product IDs, negative/decimal quantities, and non-positive or non-finite prices.
- **Update Stock:** Add or Remove stock for any existing product with live stock snapshot, projected-quantity hint, positive integer validation, and insufficient-stock protection.
- **Automatic Stock Alerts:** Dedicated Stock Alerts page and sidebar alert counter badge driven by `LOW_STOCK_LIMIT = 5` (Out of Stock at `0`, Low Stock at `1–5`, In Stock above `5`), with preselected **Restock / Update Stock** links.
- **Stock History (LIFO Stack):** Complete operation log showing newest updates first, highlighting the **Top of Stack** entry with clear `ADD` and `REMOVE` indicators.
- **Undo Last Stock Update:** Safe `POST`-only undo with a confirmation dialog, `history.pop()` reversal, automatic alert & analytics recalculation, double-submit protection, and PRG redirect.
- **Light & Dark Mode:** Default light theme with a topbar toggle, smooth transitions, and `localStorage` persistence.
- **Responsive Design:** Adapts cleanly across desktop, laptop, tablet, and mobile viewports with a collapsible sidebar drawer and scrollable tables.
- **Custom 404 Page:** Clean error page with navigation back to the dashboard.

### Terminal Application (CLI)
- Menu-driven terminal interface ([main.py](main.py)) covering Add Product, Update Stock, Search Product, Display Inventory, Undo Last Stock Update, View Update History, View Stock Alerts, and safe numeric input validation.

---

## Technologies Used

- **Backend:** Python 3, Flask (`>=3.0,<4.0`)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript, Jinja2 templates, inline Lucide SVG icons
- **Data Structures (Core Logic):**
  - **List of Lists** for inventory: `[product_id, product_name, quantity, price]`
  - **Stack (LIFO)** for stock history using `append()` and `pop()`: `[product_id, quantity, operation]`

*No SQLite database, React, Bootstrap, Tailwind, or external CDN dependencies are used.*

---

## Architecture Overview

```text
Browser (HTML / CSS / JS)           Terminal (CLI)
         │                                │
         ▼                                ▼
  app.py (Flask Routes             main.py (Menu Loop,
   & Jinja2 Templates)               input() / print())
         │                                │
         └──────────────┬─────────────────┘
                        ▼
         stockwise.py (Shared Core Logic)
         ├── inventory = []   (List of Lists)
         ├── history = []     (LIFO Stack: append / pop)
         └── LOW_STOCK_LIMIT = 5
```

- `stockwise.py` contains zero `input()`, `print()`, dictionaries, or classes.
- `app.py` connects HTTP routes and templates directly to `stockwise.py` without duplicating business logic.
- `main.py` remains an independent, fully working terminal interface guarded by `if __name__ == "__main__":`.

---

## Project Folder Structure

```text
stockwise-inventory-management/
├── app.py                   # Flask web server and routes
├── stockwise.py             # Shared core inventory & stack logic
├── main.py                  # Terminal-based CLI application
├── requirements.txt         # Python dependency (Flask)
├── .gitignore               # Ignored cache, venv, and OS files
├── README.md                # Project documentation
├── screenshots/             # Folder for real application screenshots
├── templates/
│   ├── base.html            # Shared sidebar, topbar, flash & undo modal
│   ├── dashboard.html       # Overview KPIs, alerts & recent activity
│   ├── inventory.html       # Searchable product table & details modal
│   ├── add_product.html     # Add Product form & threshold guide
│   ├── update_stock.html    # Add/Remove Stock form & live preview
│   ├── alerts.html          # Out-of-stock & low-stock alert tables
│   ├── history.html         # LIFO stock history log & undo controls
│   └── 404.html             # Custom 404 error page
└── static/
    ├── css/
    │   └── style.css        # Light/Dark themes & responsive styles
    └── js/
        └── app.js           # Theme toggle, sidebar, modals & previews
```

---

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/TushantPramanik/stockwise-inventory-management.git
   cd stockwise-inventory-management
   ```

2. Install dependencies (Python 3 recommended):

   ```bash
   pip install -r requirements.txt
   ```

---

## How to Run

### Run the Flask Web Application

```bash
python app.py
```

Open your browser at:

- **Dashboard:** `http://127.0.0.1:5000`
- **Inventory:** `http://127.0.0.1:5000/inventory`
- **Add Product:** `http://127.0.0.1:5000/add-product`
- **Update Stock:** `http://127.0.0.1:5000/update-stock`
- **Stock Alerts:** `http://127.0.0.1:5000/alerts`
- **Stock History:** `http://127.0.0.1:5000/history`

### Run the Terminal Application

```bash
python main.py
```

---

## Screenshots

Real screenshots can be saved inside the [`screenshots/`](screenshots/) directory and embedded here once captured from your running app:

| View | Suggested Filename |
| --- | --- |
| Dashboard (Light Mode) | `screenshots/dashboard-light.png` |
| Dashboard (Dark Mode) | `screenshots/dashboard-dark.png` |
| Inventory Table & Search | `screenshots/inventory.png` |
| Update Stock & Alerts | `screenshots/update-stock.png` |
| Stock History & Undo Modal | `screenshots/history-undo.png` |

---

## Current Limitations

- **In-memory storage:** Inventory and history are stored in Python lists in memory, so data resets whenever the Flask server or terminal app restarts.
- **Separate runtime memory:** Running `python app.py` and `python main.py` at the same time maintains two separate in-memory lists.
- **Settings page pending:** The **Settings** sidebar item is currently marked as upcoming (`Soon`) and not linked to a live route.
- **Development server:** `app.py` uses Flask's built-in development server for local use (not yet configured for production hosting or cloud deployment).

---

## Future Improvements

- SQLite database integration for persistent storage across restarts.
- Live **Settings** page (e.g., configurable low-stock threshold).
- Product editing and deletion workflows.
- Sales/purchase reports and CSV export.
- Production WSGI deployment configuration.

---

## Authors

- **Tushant Pramanik**
- **Ayan Saha**
- **Chandan Das**
- **Arpan Panda**

---

*Built with Python and Flask as a hands-on project demonstrating Lists, Stacks (LIFO), and full-stack web fundamentals.*

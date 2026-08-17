"""
Builds a clean, normalized SQLite database from the DataCo Smart Supply Chain
dataset (Kaggle / Mendeley Data, Constante, Silva & Pereira, 2019).

Usage:
    1. Download the dataset CSV (see README for link) and place it at
       data/dataco.csv
    2. Run: python scripts/01_build_database.py

Output:
    data/supply_chain.db  -- SQLite DB with products, customers, orders tables
"""
import pandas as pd
import sqlite3
import os

RAW_PATH = "data/dataco.csv"
DB_PATH = "data/supply_chain.db"

# Columns dropped for privacy -- the raw dataset ships with plaintext
# customer emails, names, street addresses, and even passwords.
# None of that belongs in a public repo or a business dashboard.
PII_COLUMNS = [
    "Customer Email", "Customer Fname", "Customer Lname", "Customer Password",
    "Customer Street", "Customer Zipcode", "Product Image",
    "Product Description", "Product Status", "Order Zipcode",
]


def main():
    if not os.path.exists(RAW_PATH):
        raise FileNotFoundError(
            f"{RAW_PATH} not found. Download the DataCo dataset and place it "
            f"there first (see README for the link)."
        )

    df = pd.read_csv(RAW_PATH, encoding="latin-1")
    df = df.drop(columns=[c for c in PII_COLUMNS if c in df.columns])

    conn = sqlite3.connect(DB_PATH)

    products = df[
        ["Product Card Id", "Product Name", "Product Price", "Category Id",
         "Category Name", "Department Id", "Department Name"]
    ].drop_duplicates(subset=["Product Card Id"])
    products.columns = ["product_id", "product_name", "product_price",
                         "category_id", "category_name", "department_id",
                         "department_name"]
    products.to_sql("products", conn, if_exists="replace", index=False)

    customers = df[
        ["Customer Id", "Customer Segment", "Customer City",
         "Customer State", "Customer Country"]
    ].drop_duplicates(subset=["Customer Id"])
    customers.columns = ["customer_id", "customer_segment", "customer_city",
                          "customer_state", "customer_country"]
    customers.to_sql("customers", conn, if_exists="replace", index=False)

    orders = df[
        ["Order Id", "Order Item Id", "Order Customer Id", "Product Card Id",
         "order date (DateOrders)", "shipping date (DateOrders)",
         "Shipping Mode", "Days for shipping (real)",
         "Days for shipment (scheduled)", "Delivery Status",
         "Late_delivery_risk", "Order Region", "Order Country",
         "Order State", "Order City", "Market", "Order Item Quantity",
         "Sales", "Order Item Total", "Order Item Discount",
         "Order Item Discount Rate", "Order Item Profit Ratio",
         "Order Profit Per Order", "Benefit per order"]
    ].copy()
    orders.columns = [
        "order_id", "order_item_id", "customer_id", "product_id",
        "order_date", "shipping_date", "shipping_mode",
        "days_shipping_real", "days_shipping_scheduled", "delivery_status",
        "late_delivery_risk", "order_region", "order_country", "order_state",
        "order_city", "market", "quantity", "sales", "order_item_total",
        "discount", "discount_rate", "profit_ratio", "order_profit",
        "benefit_per_order",
    ]
    orders.to_sql("orders", conn, if_exists="replace", index=False)

    conn.execute("CREATE INDEX idx_orders_region ON orders(order_region)")
    conn.execute("CREATE INDEX idx_orders_shipmode ON orders(shipping_mode)")
    conn.execute("CREATE INDEX idx_orders_prod ON orders(product_id)")
    conn.commit()
    conn.close()

    print(f"Products: {len(products)} | Customers: {len(customers)} | "
          f"Order lines: {len(orders)}")
    print(f"Database written to {DB_PATH}")


if __name__ == "__main__":
    main()

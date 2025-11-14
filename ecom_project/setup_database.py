import sqlite3
import csv
import os
from datetime import datetime

def create_tables(conn):
    cursor = conn.cursor()
    
    # Drop tables if they exist
    cursor.executescript('''
    DROP TABLE IF EXISTS customers;
    DROP TABLE IF EXISTS products;
    DROP TABLE IF EXISTS orders;
    DROP TABLE IF EXISTS order_items;
    DROP TABLE IF EXISTS payments;
    
    CREATE TABLE customers (
        customer_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        phone TEXT,
        city TEXT
    );
    
    CREATE TABLE products (
        product_id INTEGER PRIMARY KEY,
        product_name TEXT NOT NULL,
        category TEXT,
        price REAL NOT NULL
    );
    
    CREATE TABLE orders (
        order_id INTEGER PRIMARY KEY,
        customer_id INTEGER,
        order_date TEXT,
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
    );
    
    CREATE TABLE order_items (
        item_id INTEGER PRIMARY KEY,
        order_id INTEGER,
        product_id INTEGER,
        quantity INTEGER NOT NULL,
        FOREIGN KEY (order_id) REFERENCES orders(order_id),
        FOREIGN KEY (product_id) REFERENCES products(product_id)
    );
    
    CREATE TABLE payments (
        payment_id INTEGER PRIMARY KEY,
        order_id INTEGER,
        amount REAL NOT NULL,
        payment_method TEXT,
        payment_date TEXT,
        FOREIGN KEY (order_id) REFERENCES orders(order_id)
    );
    ''')
    
    conn.commit()
    print("Created database tables")

def import_csv_to_table(conn, filename, table_name):
    cursor = conn.cursor()
    
    # Read CSV file
    with open(f'data/{filename}', 'r') as f:
        reader = csv.reader(f)
        headers = next(reader)  # Skip header
        
        # Create placeholders for SQL query
        placeholders = ', '.join(['?' for _ in headers])
        columns = ', '.join(headers)
        
        # Insert data
        for row in reader:
            # Convert empty strings to None for database NULL
            row = [None if x == '' else x for x in row]
            try:
                cursor.execute(f'INSERT INTO {table_name} ({columns}) VALUES ({placeholders})', row)
            except sqlite3.Error as e:
                print(f"Error inserting row {row} into {table_name}: {e}")
    
    conn.commit()
    print(f"Imported {filename} to {table_name}")

def main():
    # Create data directory if it doesn't exist
    os.makedirs('data', exist_ok=True)
    
    # Connect to SQLite database (creates it if it doesn't exist)
    conn = sqlite3.connect('ecom.db')
    print("Connected to SQLite database")
    
    try:
        # Create tables
        create_tables(conn)
        
        # Import data from CSV files
        import_csv_to_table(conn, 'customers.csv', 'customers')
        import_csv_to_table(conn, 'products.csv', 'products')
        import_csv_to_table(conn, 'orders.csv', 'orders')
        import_csv_to_table(conn, 'order_items.csv', 'order_items')
        import_csv_to_table(conn, 'payments.csv', 'payments')
        
        print("\nDatabase setup complete!")
        
        # Display record counts
        cursor = conn.cursor()
        tables = ['customers', 'products', 'orders', 'order_items', 'payments']
        for table in tables:
            cursor.execute(f'SELECT COUNT(*) FROM {table}')
            count = cursor.fetchone()[0]
            print(f"{table}: {count} records")
            
    except Exception as e:
        print(f"Error: {e}")
    finally:
        conn.close()
        print("\nDatabase connection closed")

if __name__ == "__main__":
    main()

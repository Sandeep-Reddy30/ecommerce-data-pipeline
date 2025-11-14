import csv
from faker import Faker
import random
from datetime import datetime, timedelta

# Initialize Faker
fake = Faker()

# Create data directory if it doesn't exist
import os
os.makedirs('data', exist_ok=True)

def generate_customers(num=20):
    with open('data/customers.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['customer_id', 'name', 'email', 'phone', 'city'])
        for i in range(1, num + 1):
            name = fake.name()
            email = f"{name.lower().replace(' ', '.')}@example.com"
            writer.writerow([i, name, email, fake.phone_number(), fake.city()])

def generate_products(num=15):
    categories = ['Electronics', 'Clothing', 'Home & Kitchen', 'Books', 'Sports']
    with open('data/products.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['product_id', 'product_name', 'category', 'price'])
        for i in range(1, num + 1):
            category = random.choice(categories)
            if category == 'Electronics':
                name = f"{fake.word().capitalize()} {random.choice(['Smartphone', 'Laptop', 'Headphones', 'Smartwatch'])}"
                price = round(random.uniform(50, 2000), 2)
            elif category == 'Clothing':
                name = f"{fake.color_name().capitalize()} {fake.word().capitalize()} {random.choice(['Shirt', 'Pants', 'Dress', 'Jacket'])}"
                price = round(random.uniform(15, 200), 2)
            else:
                name = f"{fake.word().capitalize()} {fake.word().capitalize()}"
                price = round(random.uniform(5, 500), 2)
            writer.writerow([i, name, category, price])

def generate_orders(num=30):
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2023, 12, 31)
    with open('data/orders.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['order_id', 'customer_id', 'order_date'])
        for i in range(1, num + 1):
            customer_id = random.randint(1, 20)  # Assuming 20 customers
            order_date = fake.date_time_between(start_date=start_date, end_date=end_date).strftime('%Y-%m-%d %H:%M:%S')
            writer.writerow([i, customer_id, order_date])

def generate_order_items(num_orders=30, max_items_per_order=5):
    with open('data/order_items.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['item_id', 'order_id', 'product_id', 'quantity'])
        item_id = 1
        for order_id in range(1, num_orders + 1):
            num_items = random.randint(1, max_items_per_order)
            products = random.sample(range(1, 16), num_items)  # Assuming 15 products
            for product_id in products:
                quantity = random.randint(1, 5)
                writer.writerow([item_id, order_id, product_id, quantity])
                item_id += 1

def generate_payments():
    with open('data/order_items.csv', 'r') as f:
        reader = csv.DictReader(f)
        order_items = list(reader)
    
    with open('data/products.csv', 'r') as f:
        reader = csv.DictReader(f)
        products = {int(row['product_id']): float(row['price']) for row in reader}
    
    order_totals = {}
    for item in order_items:
        order_id = int(item['order_id'])
        product_id = int(item['product_id'])
        quantity = int(item['quantity'])
        price = products[product_id]
        order_totals[order_id] = order_totals.get(order_id, 0) + (price * quantity)
    
    payment_methods = ['Credit Card', 'Debit Card', 'PayPal', 'UPI', 'Net Banking']
    
    with open('data/payments.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['payment_id', 'order_id', 'amount', 'payment_method', 'payment_date'])
        
        for i, (order_id, amount) in enumerate(order_totals.items(), 1):
            payment_date = fake.date_time_this_year().strftime('%Y-%m-%d %H:%M:%S')
            writer.writerow([i, order_id, round(amount, 2), random.choice(payment_methods), payment_date])

if __name__ == "__main__":
    print("Generating synthetic e-commerce data...")
    generate_customers()
    print("Generated customers.csv")
    generate_products()
    print("Generated products.csv")
    generate_orders()
    print("Generated orders.csv")
    generate_order_items()
    print("Generated order_items.csv")
    generate_payments()
    print("Generated payments.csv")
    print("\nData generation complete! Files are saved in the 'data' directory.")

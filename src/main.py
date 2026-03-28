import pandas as pd
from faker import Faker
import random

def generate_fake_data():
    fake = Faker("en_US") # Initialize Faker for US-style

    # Customers
    customer_ids = random.sample(range(1, 3001), 300) # 300 unique customers
    customer_data = []
    for customer_id in customer_ids:
        first_name = fake.first_name()
        last_name = fake.last_name()
        email = fake.unique.email() # ensure unique emails
        signup_date = fake.date_between(start_date='-6m', end_date='today') 
        country = fake.country()
        income_level = random.choices(['Low', 'Middle', 'High'], 
                                    weights=[0.3, 0.5, 0.2], k=1)[0] # weighted income distribution
        customer_data.append((customer_id, first_name, last_name, email, signup_date, country, income_level))
        
    customers = pd.DataFrame(customer_data, columns=['customer_id', 'first_name', 'last_name', 'email', 'signup_date', 'country', 'income_level'])

    # Products
    product_data = []
    product_id = 0
    for i in range(50): # generate 50 products
        product_id += 1
        brand = fake.company()
        product_name = f'{brand} shoes'
        unit_price = round(random.uniform(400, 1000), 2)
        cost = round(random.uniform(100, min(300, unit_price)), 2) # cost always lower than price
        product_data.append((product_id, brand, product_name, unit_price, cost))
        
    products = pd.DataFrame(product_data, columns=['product_id', 'brand', 'product_name', 'unit_price', 'cost'])

    # Orders
    customer_ids = customers['customer_id'].tolist()

    order_data = []
    order_id = 0

    for _ in range(30000): # generate 30k orders
        order_id += 1
        customer_id = random.choice(customer_ids)
        order_date = fake.date_between(start_date='-6m', end_date='today')
        order_status = random.choices(['Placed', 'Ongoing', 'Processed'],
                                    weights=[0.05, 0.1, 0.85], k=1)[0]
        order_data.append((order_id, customer_id, order_date, order_status))
    
    orders = pd.DataFrame(order_data, columns=['order_id', 'customer_id', 'order_date', 'order_status'])   

    # Order Items
    product_ids = products['product_id'].tolist()
    order_ids = orders['order_id'].tolist()

    order_items_data = []
    order_item_id = 1

    for order_id in order_ids:
        n_items = random.randint(1, 5) # 1-5 products per order
        chosen_products = random.sample(product_ids, k=min(n_items,len(product_ids)))
        for product_id in chosen_products:
            quantity = random.randint(1, 4)
            order_items_data.append((order_item_id, order_id, product_id, quantity))
            order_item_id += 1

    order_items = pd.DataFrame(order_items_data, columns=['order_item_id', 'order_id', 'product_id', 'quantity'])
    
    # Return all generated tables
    return customers, products, orders, order_items  
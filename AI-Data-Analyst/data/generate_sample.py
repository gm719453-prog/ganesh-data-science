import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set random seed for reproducibility
np.random.seed(42)

# Generate 200 rows of sales data
n_rows = 200

categories = ['Electronics', 'Furniture', 'Office Supplies', 'Clothing']
products = {
    'Electronics': ['Laptop', 'Smartphone', 'Headphones', 'Smartwatch'],
    'Furniture': ['Office Chair', 'Desk', 'Bookshelf', 'Sofa'],
    'Office Supplies': ['Binder', 'Paper', 'Pens', 'Stapler'],
    'Clothing': ['T-shirt', 'Jeans', 'Jacket', 'Sneakers']
}
regions = ['North', 'East', 'South', 'West']

data = []
start_date = datetime(2025, 1, 1)

for i in range(n_rows):
    date = start_date + timedelta(days=int(np.random.randint(0, 180)))
    category = np.random.choice(categories)
    product = np.random.choice(products[category])
    region = np.random.choice(regions)
    
    quantity = int(np.random.randint(1, 10))
    # Base price plus some noise
    base_price = {
        'Laptop': 800, 'Smartphone': 500, 'Headphones': 80, 'Smartwatch': 150,
        'Office Chair': 120, 'Desk': 200, 'Bookshelf': 150, 'Sofa': 500,
        'Binder': 10, 'Paper': 5, 'Pens': 3, 'Stapler': 12,
        'T-shirt': 20, 'Jeans': 45, 'Jacket': 80, 'Sneakers': 90
    }[product]
    
    price = round(base_price * np.random.uniform(0.9, 1.1), 2)
    sales = round(price * quantity, 2)
    
    # Margin calculation
    margin = {
        'Electronics': 0.15, 'Furniture': 0.20, 'Office Supplies': 0.40, 'Clothing': 0.35
    }[category]
    profit = round(sales * (margin + np.random.uniform(-0.05, 0.05)), 2)
    
    customer_age = int(np.random.randint(18, 65))
    
    # Introduce some artificial missing values and duplicates for cleaning testing
    if i in [10, 50, 100]:
        profit = np.nan
    if i in [25, 75]:
        customer_age = np.nan
        
    data.append({
        'Date': date.strftime('%Y-%m-%d'),
        'Product': product,
        'Category': category,
        'Region': region,
        'Quantity': quantity,
        'Price': price,
        'Sales': sales,
        'Profit': profit,
        'Customer_Age': customer_age
    })

# Add a couple of duplicate rows
df = pd.DataFrame(data)
df = pd.concat([df, df.iloc[[10, 20]]], ignore_index=True)

df.to_csv('data/sample_sales.csv', index=False)
print("Sample sales dataset generated successfully!")

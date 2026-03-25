import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Settings
num_rows = 5000
brands = ['Toyota', 'Ford', 'Honda', 'Tesla', 'BMW', 'Hyundai']
regions = ['North', 'South', 'East', 'West', 'Central']
body_styles = ['SUV', 'Sedan', 'Hatchback', 'Truck', 'Coupe']

# Generate Data
data = {
    'Date': [datetime(2025, 1, 1) + timedelta(days=np.random.randint(0, 365)) for _ in range(num_rows)],
    'Brand': np.random.choice(brands, num_rows),
    'Model': [f"Model_{i}" for i in np.random.randint(1, 20, num_rows)],
    'Body_Style': np.random.choice(body_styles, num_rows),
    'Region': np.random.choice(regions, num_rows),
    'Price': np.random.randint(20000, 85000, num_rows),
    'Units_Sold': np.random.randint(1, 5, num_rows),
}

df = pd.DataFrame(data)
df['Total_Revenue'] = df['Price'] * df['Units_Sold']

# Save to CSV
df.to_csv('car_sales_data.csv', index=False)
print("Dataset created: car_sales_data.csv")
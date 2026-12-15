
import pandas as pd
import numpy as np
import os

# Reproducible random data
np.random.seed(42)

# Number of records
n = 1000

# Generate data
df = pd.DataFrame({
    "Order_ID": [f"ORD{i:04d}" for i in range(1, n + 1)],

    "Order_Date": pd.date_range(
        start="2024-01-01",
        periods=n,
        freq="D"
    ).astype(str),

    "Customer_ID": [
        f"CUST{np.random.randint(1, 201):04d}"
        for _ in range(n)
    ],

    "Customer_Name": np.random.choice(
        ["Rahul", "Priya", "Amit", "Sneha",
         "John", "David", "Anita", "Kiran"],
        n
    ),

    "Email": [
        f"customer{i}@gmail.com" for i in range(n)
    ],

    "Product": np.random.choice(
        ["Laptop", "Mobile", "Headphones",
         "Keyboard", "Mouse", "Monitor"],
        n
    ),

    "Category": np.random.choice(
        ["Electronics", "Accessories", "Electronics"],
        n
    ),

    "Quantity": np.random.randint(1, 10, n),

    "Unit_Price": np.random.choice(
        [500, 1000, 1500, 2000, 2500, 5000],
        n
    ),

    "Discount": np.random.choice(
        [0, 0.05, 0.10, 0.15, 0.20],
        n
    ),

    "Region": np.random.choice(
        ["North", "South", "East", "West"],
        n
    ),

    "Payment_Method": np.random.choice(
        ["Credit Card", "Debit Card", "UPI", "Cash"],
        n
    ),

    "Order_Status": np.random.choice(
        ["Completed", "Pending", "Cancelled", "Returned"],
        n
    ),

    "Sales_Rep": np.random.choice(
        ["Ravi", "Neha", "Arjun", "Meena"],
        n
    ),

    "Shipping_Cost": np.random.randint(30, 300, n),

    "Internal_Notes": [
        f"Internal note {i}" for i in range(n)
    ]
})

# Introduce missing values
for col in ["Customer_Name", "Email", "Region",
            "Quantity", "Unit_Price", "Discount"]:
    indices = np.random.choice(df.index, 20, replace=False)
    df.loc[indices, col] = np.nan

# Introduce duplicate records
duplicates = df.sample(15, random_state=42)
df = pd.concat([df, duplicates], ignore_index=True)

# Introduce inconsistent text
df.loc[0:10, "Region"] = " north "
df.loc[11:20, "Category"] = "electronics"
df.loc[21:30, "Payment_Method"] = "upi "

# Introduce invalid data
df.loc[31:35, "Quantity"] = -5
df.loc[36:40, "Discount"] = 1.5
df.loc[41:45, "Unit_Price"] = -100

# Introduce invalid dates
df.loc[46:48, "Order_Date"] = "invalid_date"

# Introduce missing order IDs
df.loc[49:51, "Order_ID"] = np.nan

# Create an extra unwanted column
df["Temporary_Column"] = "Remove this"

# Save raw dataset
os.makedirs("data/raw", exist_ok=True)

df.to_csv(
    "data/raw/retail_sales_raw.csv",
    index=False
)

print("Dataset created successfully!")
print("Shape:", df.shape)

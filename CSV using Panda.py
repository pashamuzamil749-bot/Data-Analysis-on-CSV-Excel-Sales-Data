# Import required libraries
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the Excel file
# Make sure your file is in the same folder as this script, or give the full path
df = pd.read_excel("sales.xlsx")

# 2. Explore the data
print("First 5 rows of data:")
print(df.head(), "\n")

print("Data Info:")
print(df.info(), "\n")

print("Shape of Data (rows, columns):", df.shape, "\n")

# 3. Group and analyze

# Total sales by Product
sales_by_product = df.groupby("Product")["Sales"].sum()
print("Total Sales by Product:\n", sales_by_product, "\n")

# Total sales by Region
sales_by_region = df.groupby("Region")["Sales"].sum()
print(" Total Sales by Region:\n", sales_by_region, "\n")

# 4. Visualization

# Plot: Sales by Product
sales_by_product.plot(kind="bar", title="Total Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.show()

# Plot: Sales by Region
sales_by_region.plot(kind="bar", color="orange", title="Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.show()
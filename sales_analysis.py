
import pandas as pd

# Load the sales dataset
data = pd.read_csv("sales_data.csv")

# Display first five rows
print(data.head())

# Display dataset information
print(data.info())

# Calculate revenue for each order
data["Revenue"] = data["Price"] * data["Quantity"]

# Calculate total sales
total_sales = data["Revenue"].sum()

print("Total Sales Revenue:", total_sales)

# Product-wise sales analysis

product_sales = data.groupby("Product")["Revenue"].sum()

print("\nProduct-wise Sales:")
print(product_sales)

# Find the highest revenue product
highest_product = product_sales.idxmax()

print("\nHighest Revenue Product:", highest_product)

# City-wise sales analysis

city_sales = data.groupby("City")["Revenue"].sum()

print("\nCity-wise Sales:")
print(city_sales)

# Find the highest sales city
highest_city = city_sales.idxmax()

print("\nHighest Sales City:", highest_city)

import matplotlib.pyplot as plt

# Create product-wise bar chart
product_sales.plot(kind="bar")

plt.title("Product-wise Sales Analysis")
plt.xlabel("Product Name")
plt.ylabel("Revenue")

plt.xticks(rotation=45)
plt.tight_layout()

plt.show()

# Monthly sales analysis

data["Date"] = pd.to_datetime(data["Date"])

data["Month"] = data["Date"].dt.month_name()

monthly_sales = data.groupby("Month")["Revenue"].sum()

print("\nMonthly Sales:")
print(monthly_sales)

# Find highest sales month
highest_month = monthly_sales.idxmax()

print("\nHighest Sales Month:", highest_month)

# Create monthly sales graph
monthly_sales.plot(kind="bar")

plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Revenue")

plt.tight_layout()
plt.show()
# Check missing values
print("\nMissing Values:")
print(data.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(data.duplicated().sum())

# Remove duplicate records
data = data.drop_duplicates()

print("\nAfter removing duplicates:")
print(data.shape)

# Sales statistics

print("\nSales Statistics")

print("Average Revenue:", data["Revenue"].mean())

print("Highest Order Revenue:", data["Revenue"].max())

print("Lowest Order Revenue:", data["Revenue"].min())

print("Total Quantity Sold:", data["Quantity"].sum())

# SALES DASHBOARD

print("\n========== SALES DASHBOARD ==========")

# Total Revenue
total_revenue = data["Revenue"].sum()

# Total Orders
total_orders = data["Order_ID"].nunique()

# Best Selling Product
best_product = data.groupby("Product")["Quantity"].sum().idxmax()

# Highest Sales City
best_city = data.groupby("City")["Revenue"].sum().idxmax()

print("\nTotal Revenue:", total_revenue)

print("Total Orders:", total_orders)

print("Best Selling Product:", best_product)

print("Highest Sales City:", best_city)

print("\n====================================")
# Visual Sales Dashboard

plt.figure(figsize=(10, 6))

plt.subplot(2, 2, 1)
product_sales.plot(kind="bar")
plt.title("Product-wise Sales")

plt.subplot(2, 2, 2)
city_sales.plot(kind="bar")
plt.title("City-wise Sales")

plt.subplot(2, 2, 3)
monthly_sales.plot(kind="bar")
plt.title("Monthly Sales")

plt.tight_layout()
plt.show()

# Business Insights

print("\n===== BUSINESS INSIGHTS =====")

print("1. Laptop is the highest revenue-generating product.")

print("2. Chennai is the highest revenue-generating city.")

print("3. Total revenue generated is:", total_revenue)

print("4. Total orders received:", total_orders)

print("5. Best-selling product by quantity:", best_product)

print("=============================")



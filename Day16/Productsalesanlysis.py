# product Sales & Profit Analysis

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

sales = np.array([200, 300, 250, 400, 350])
profit = np.array([50, 70, 60, 90, 80])
products = ["A", "B", "C", "D", "E"]

df = pd.DataFrame({
    "Product": products,
    "Sales": sales,
    "Profit": profit
})

print(df)

# Line Graph
plt.plot(products, sales, marker="o")
plt.title("Product Sales Trend")
plt.xlabel("Products")
plt.ylabel("Sales")
plt.show()

# Bar Chart
plt.bar(products, sales)
plt.title("Product vs Sales")
plt.xlabel("Products")
plt.ylabel("Sales")
plt.show()

# Pie Chart
plt.pie(sales, labels=products, autopct="%1.1f%%")
plt.title("Product Sales Contribution")
plt.show()

# Histogram
plt.hist(profit, bins=5)
plt.title("Profit Distribution")
plt.xlabel("Profit")
plt.ylabel("Frequency")
plt.show()

# Scatter Plot
plt.scatter(sales, profit)
plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.show()

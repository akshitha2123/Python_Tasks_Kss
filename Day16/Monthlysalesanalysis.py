# Monthly Sales Analysis

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

sales = np.array([100, 150, 200, 180, 220, 300])
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

df = pd.DataFrame({
    "Month": months,
    "Sales": sales
})

print(df)

# Line Graph
plt.plot(months, sales, marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.show()

# Bar Chart
plt.bar(months, sales)
plt.title("Month-wise Sales")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.show()

# Pie Chart
plt.pie(sales, labels=months, autopct="%1.1f%%")
plt.title("Monthly Sales Contribution")
plt.show()

# Histogram
plt.hist(sales, bins=5)
plt.title("Sales Frequency")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.show()

# Scatter Plot
plt.scatter(range(len(sales)), sales)
plt.title("Month Index vs Sales")
plt.xlabel("Month Index")
plt.ylabel("Sales")
plt.show()

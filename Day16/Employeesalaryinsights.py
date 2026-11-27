# Employee Salary Insights

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

salaries = np.array([25000, 30000, 28000, 40000, 50000, 35000])
departments = ["HR", "IT", "HR", "IT", "Sales", "Sales"]

df = pd.DataFrame({
    "Department": departments,
    "Salary": salaries
})

print(df)

# Line Graph
plt.plot(range(len(salaries)), salaries, marker="o")
plt.title("Salary Trend")
plt.xlabel("Employee Index")
plt.ylabel("Salary")
plt.show()

# Bar Chart
plt.bar(departments, salaries)
plt.title("Department-wise Salary")
plt.xlabel("Department")
plt.ylabel("Salary")
plt.show()

# Pie Chart
dept_count = df["Department"].value_counts()

plt.pie(dept_count.values,
        labels=dept_count.index,
        autopct="%1.1f%%")
plt.title("Department Distribution")
plt.show()

# Histogram
plt.hist(salaries, bins=5)
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.show()

# Scatter Plot
plt.scatter(range(len(salaries)), salaries)
plt.title("Index vs Salary")
plt.xlabel("Index")
plt.ylabel("Salary")
plt.show()

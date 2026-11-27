# Student Performance Dashboard

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

marks = np.array([45, 67, 89, 56, 72, 91, 38])
students = ["A", "B", "C", "D", "E", "F", "G"]

df = pd.DataFrame({
    "Students": students,
    "Marks": marks
})

print(df)

# Line Graph
plt.plot(students, marks, marker="o")
plt.title("Student Marks Trend")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# Bar Chart
plt.bar(students, marks)
plt.title("Student vs Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# Pie Chart
passed = np.sum(marks > 50)
failed = np.sum(marks <= 50)

plt.pie([passed, failed],
        labels=["Pass", "Fail"],
        autopct="%1.1f%%")
plt.title("Pass vs Fail")
plt.show()

# Histogram
plt.hist(marks, bins=5)
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

# Scatter Plot
plt.scatter(range(len(marks)), marks)
plt.title("Index vs Marks")
plt.xlabel("Index")
plt.ylabel("Marks")
plt.show()

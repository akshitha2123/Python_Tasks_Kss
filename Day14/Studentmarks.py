# Student Marks DataFrame Analysis
import pandas as pd

data = pd.DataFrame({
    "Name": ["A", "B", "C"],
    "Math": [80, 70, 60],
    "Science": [90, 60, 70]
})

data["Total"] = data["Math"] + data["Science"]

print("Student Marks:")
print(data)

highest = data.loc[data["Total"].idxmax()]

print("\nHighest Marks Student:")
print(highest)

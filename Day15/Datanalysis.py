# Data Analysis Tool (NumPy + Pandas)

import numpy as np
import pandas as pd

# Generate student marks
marks = np.array([45, 75, 90, 35, 60])

# Create DataFrame
df = pd.DataFrame({
    "Student": ["A", "B", "C", "D", "E"],
    "Marks": marks
})

print("Student Data:")
print(df)

# Filter passing students
passed = df[df["Marks"] >= 50]

print("\nPassed Students:")
print(passed)

# Calculate mean
average = np.mean(marks)

print("\nAverage Marks:", average)

# Print results using loop
print("\nStudent Results:")

for index, row in df.iterrows():
    if row["Marks"] >= 50:
        print(row["Student"], "- Pass")
    else:
        print(row["Student"], "- Fail")

# Data Cleaning + Visualization
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

data = np.array([100, np.nan, 200, 150, np.nan, 300])

# Convert into Series
s = pd.Series(data)

# Calculate mean
avg = s.mean()

# Replace NaN with mean
cleaned = s.fillna(avg)

print("Original Data:")
print(s)

print("\nAverage:", avg)

print("\nCleaned Data:")
print(cleaned)

# Line Graph
plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.plot(cleaned, marker="o")
plt.title("Cleaned Data Line Graph")
plt.xlabel("Index")
plt.ylabel("Values")
plt.grid()

# Filter values greater than average
filtered = cleaned[cleaned > avg]

plt.subplot(1, 2, 2)
plt.bar(filtered.index, filtered.values)
plt.title("Values Above Average")
plt.xlabel("Index")
plt.ylabel("Values")

plt.tight_layout()
plt.show()

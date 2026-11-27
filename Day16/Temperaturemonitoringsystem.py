
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

temps = np.array([28, 30, 32, 35, 33, 31, 29])
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

df = pd.DataFrame({
    "Day": days,
    "Temperature": temps
})

# Temperature Monitoring System
print(df)

# Line Graph
plt.plot(days, temps, marker="o")
plt.title("Daily Temperature Trend")
plt.xlabel("Days")
plt.ylabel("Temperature")
plt.show()

# Bar Chart
plt.bar(days, temps)
plt.title("Day-wise Temperature")
plt.xlabel("Days")
plt.ylabel("Temperature")
plt.show()

# Pie Chart
high = np.sum(temps > 30)
low = np.sum(temps <= 30)

plt.pie([high, low],
        labels=["High", "Low"],
        autopct="%1.1f%%")
plt.title("High vs Low Temperature")
plt.show()

# Histogram
plt.hist(temps, bins=5)
plt.title("Temperature Frequency")
plt.xlabel("Temperature")
plt.ylabel("Frequency")
plt.show()

# Scatter Plot
plt.scatter(range(len(temps)), temps)
plt.title("Day Index vs Temperature")
plt.xlabel("Day Index")
plt.ylabel("Temperature")
plt.show()

# Missing City Data (NaN Handling)
import pandas as pd

cities = {
    "Delhi": 2000000,
    "Mumbai": 3000000,
    "Chennai": 1500000
}

index = ["Delhi", "Chennai", "Bangalore"]

s = pd.Series(cities, index=index)

print("City Population:")
print(s)

print("\nMissing Values:")
print(s.isna())

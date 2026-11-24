# Complex DataFrame Transformation
import pandas as pd

df = pd.DataFrame({
    "Name": ["A", "B", "C", "D"],
    "Marks": [50, 80, 30, 90]
})

df["Status"] = df["Marks"].apply(
    lambda x: "Fail" if x < 50 else "Pass"
)

print("Student Status:")
print(df)

passed_students = df[df["Status"] == "Pass"]

print("\nPassed Students:")
print(passed_students)

average = passed_students["Marks"].mean()

print("\nAverage Marks of Passed Students:", average)

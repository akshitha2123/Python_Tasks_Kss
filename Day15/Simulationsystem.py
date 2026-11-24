# Advanced Simulation System


import random
import numpy as np
import pandas as pd
import math

# Student class
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 50:
            return "C"
        else:
            return "Fail"

try:
    names = ["Akash", "Ravi", "Priya", "John", "Sneha"]

    # Generate random marks
    marks = np.array([
        random.randint(30, 100) for i in range(5)
    ])

    students = []

    for i in range(5):
        student = Student(names[i], marks[i])
        students.append(student)

    # Create report
    results = []

    for student in students:
        results.append({
            "Name": student.name,
            "Marks": student.marks,
            "Grade": student.grade()
        })

    df = pd.DataFrame(results)

    print("Exam Results:")
    print(df)

    # Calculate statistics
    average = math.ceil(np.mean(marks))
    highest = np.max(marks)
    lowest = np.min(marks)

    print("\nAverage Marks:", average)
    print("Highest Marks:", highest)
    print("Lowest Marks:", lowest)

    # Save report
    df.to_csv("exam_report.csv", index=False)

    print("\nReport saved successfully!")

except Exception as e:
    print("Error:", e)

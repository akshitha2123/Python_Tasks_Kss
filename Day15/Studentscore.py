# Student Score Processor

import math

students = [
    ("Akash", 75),
    ("Ravi", 45),
    ("Priya", 85),
    ("John", 60),
    ("Sneha", 40)
]

# Convert list of tuples into dictionary
student_dict = dict(students)

print("Student Dictionary:", student_dict)

# Find students scoring above 50
total = 0
count = 0

for name, marks in student_dict.items():
    if marks > 50:
        print(name, ":", marks)
        total += marks
        count += 1

# Calculate average
average = math.ceil(total / count)

print("Average Marks:", average)

# Store results in text file
with open("students.txt", "w") as file:
    file.write(str(student_dict))
    file.write("\nAverage Marks: " + str(average))

print("Results saved successfully!")

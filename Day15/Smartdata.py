# Smart Data Processing Pipeline


import numpy as np
import pandas as pd
import time

# Create input file
with open("numbers.txt", "w") as file:
    file.write("10\n20\n30\n40\n50\n")

# Decorator to measure execution time
def calculate_time(func):
    def wrapper():
        start = time.time()
        result = func()
        end = time.time()
        print("Execution Time:", end - start)
        return result
    return wrapper

# Generator to read numbers
def read_numbers():
    with open("numbers.txt", "r") as file:
        for line in file:
            yield line.strip()

@calculate_time
def process_data():
    numbers = []

    try:
        for value in read_numbers():
            numbers.append(float(value))

        arr = np.array(numbers)

        mean = np.mean(arr)
        std = np.std(arr)

        df = pd.DataFrame({
            "Mean": [mean],
            "Standard Deviation": [std]
        })

        print(df)

        return df

    except ValueError:
        print("Invalid data found!")

    except FileNotFoundError:
        print("File not found!")

process_data()

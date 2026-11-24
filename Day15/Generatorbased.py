# . Generator-Based Log Reader

# Create sample log file
with open("system_log.txt", "w") as file:
    file.write("INFO: Login\n")
    file.write("ERROR: File missing\n")
    file.write("INFO: Dashboard opened\n")
    file.write("ERROR: Connection failed\n")
    file.write("ERROR: File missing\n")

# Generator function
def read_logs():
    with open("system_log.txt", "r") as file:
        for line in file:
            yield line.strip()

error_count = {}

# Process logs
for log in read_logs():
    if "ERROR" in log:
        print(log)

        error_count[log] = error_count.get(log, 0) + 1

print("\nError Count:")
for error, count in error_count.items():
    print(error, ":", count)

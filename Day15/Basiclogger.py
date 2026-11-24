# Basic File Logger

try:
    with open("log.txt", "a") as file:

        while True:
            log = input("Enter an action (type exit to stop): ")

            if log.lower() == "exit":
                break

            file.write(log + "\n")

    print("Logs saved successfully!")

except FileNotFoundError:
    print("File not found!")

except PermissionError:
    print("Permission denied!")

except Exception as e:
    print("Error:", e)

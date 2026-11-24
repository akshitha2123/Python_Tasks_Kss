# Decorator-Based Access Control

# Store user roles
users = {
    "Akash": "admin",
    "Ravi": "user"
}

current_user = "Akash"

# Create decorator
def check_role(func):
    def wrapper():
        if users.get(current_user) == "admin":
            func()
        else:
            print("Access Denied!")

    return wrapper

@check_role
def view_dashboard():
    print("Welcome to Admin Dashboard!")

@check_role
def delete_data():
    print("Data deleted successfully!")

# Call functions
view_dashboard()
delete_data()

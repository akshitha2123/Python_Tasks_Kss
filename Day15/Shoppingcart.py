# Shopping Cart System

cart = ["Apple", "Banana", "Apple", "Mango"]

# Remove duplicates
cart = set(cart)

prices = {
    "Apple": 30,
    "Banana": 20,
    "Mango": 50
}

total = 0

print("Shopping Cart:")

try:
    for item in cart:
        price = prices[item]
        print(item, ":", price)
        total += price

    print("Total Cost:", total)

except KeyError:
    print("Invalid item!")

except Exception:
    print("Something went wrong!")

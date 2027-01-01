# . Shopping Bill Calculator
# Your logic is correct. You understood the sequence:
# 1. Take customer name.
# 2. Take product price.
# 3. Take quantity.
# 4. Calculate total.
# 5. Display the result.



name = input("Enter name: ")

price = float(input("Enter the price: "))
quantity = int(input("Enter quantity: "))

total = price * quantity

print(f"Customer: {name}")
print(f"Total Bill: ₹{total}")
# # Real-world mini-project: ATM simulator

# Requirements:
# 1. Ask the user for their account balance.
# 2. Ask how much they want to withdraw.
# 3. If withdrawal amount is greater than balance, print "Insufficient Balance".
# 4. If withdrawal amount is valid, calculate the remaining balance.
# 5. If withdrawal amount is zero or negative, print "Invalid Amount".

balance = int(input("Enter your balance: "))
withdraw = int(input("Enter withdrawal amount: "))

if withdraw <= 0:
    print("Invalid withdrawal amount")

elif withdraw > balance:
    print("Insufficient balance")

else:
    remaining = balance - withdraw
    print("Withdrawal successful")
    print("Remaining balance:", remaining)
    
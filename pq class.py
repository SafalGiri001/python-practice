# Initial balance
balance = 1000

print("Welcome to XYZ Banking")
print("Number 1: Check Balance")
print("Number 2: Deposit Money")
print("Number 3: Withdraw Money")

# Take user input
choice = int(input("Enter your choice: "))

if choice == 1:
    print("Your current balance is:", balance)

elif choice == 2:
    deposit = float(input("Enter amount to deposit: "))
    balance = balance + deposit
    print("Amount deposited successfully.")
    print("Updated balance is:", balance)

elif choice == 3:
    withdraw = float(input("Enter amount to withdraw: "))
    if withdraw <= balance:
        balance = balance - withdraw
        print("Please collect your cash.")
        print("Remaining balance is:", balance)
    else:
        print("Insufficient balance!")

else:
    print("Invalid choice. Please try again.")
Account = []
AccDetails = []
#AccDetails is in order Balance, Overdraft Limit, Withdrawal Limit

#Declaring lists

Size = 0

bol = True
while bol == True:
    id = int(input("Please enter account ID: "))
    if id >= Size and id < 0:
        bol =False
    else:
        bol = True

bol = True
while bol == True:
    Name = input("Please enter account name: ")
    Password = input("Please enter account password: ")
    if Name == Account[id,0] and Password == Account[id,1]:
        bol = False
    else:
        bol = True

option = int(input("Choose an option: 1. Check Balance 2. Withdraw 3. Deposit 4. Exit: "))

def check_balance(id):
    print("Your balance is: ", AccDetails[id,0])

def withdraw(id, amount):
    if amount <= AccDetails[id,0] + AccDetails[id,1] and amount <= AccDetails[id,2]:
        AccDetails[id,0] -= amount
        print("Withdrawal successful. New balance is: ", AccDetails[id,0])
    else:
        print("Withdrawal failed. Check your balance and limits.")

def deposit(id, amount):
    AccDetails[id,0] += amount
    print("Deposit successful. New balance is: ", AccDetails[id,0])

if option == "1":
    check_balance(id)
elif option == "2":
    withdraw_amount = float(input("Enter amount to withdraw: "))
    withdraw(id, withdraw_amount)
elif option == "3":
    deposit_amount = float(input("Enter amount to deposit: "))
    deposit(id, deposit_amount)
elif option == "4":
    print("Exiting...")
else:
    print("Invalid option. Please try again.")
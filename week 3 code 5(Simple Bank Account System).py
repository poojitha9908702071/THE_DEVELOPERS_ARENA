balance = 0

def deposit(amount):
    global balance
    balance += amount
    print("Deposited:", amount)

def withdraw(amount):
    global balance
    if balance >= amount:
        balance -= amount
        print("Withdrawn:", amount)
    else:
        print("Insufficient balance!")

deposit(500)
withdraw(200)
print("Balance:", balance)

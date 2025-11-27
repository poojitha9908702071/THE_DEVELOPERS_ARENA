correct_user = "admin"
correct_pass = "1234"

user = input("Enter username: ")
password = input("Enter password: ")

if user == correct_user and password == correct_pass:
    print("✔ Login Successful! Welcome!")
else:
    print("❌ Login Failed! Incorrect credentials.")

while True:
     username = input("Enter your username: ")
     password = input("Enter password: ")
     confirm_password = input("Confirm your password: ")
     if password == confirm_password:
         print("Your account was successfully created")
         break
     else:
         print("Password do not match!!!")
print("Welcome {}" .format(username))

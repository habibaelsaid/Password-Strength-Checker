password = input("Enter your password: ")
while True:
    if len(password) >= 8 and any(char.isdigit() for char in password) and any(char.isupper() for char in password) and any(char.islower() for char in password) and any(char in "!@#$%^&*()-_=+[{]}\|;:'\",<.>/?`~" for char in password):
        print("Strong password")
        break
    else:
        print("Weak password. Please enter a stronger password.")
        password = input("Enter your password: ")
        
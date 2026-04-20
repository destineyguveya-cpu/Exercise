def login():
    username = "Destiny"
    password = "Python123"

    user_input = input("Enter username: ")
    pass_input = input("Enter password: ")

    if user_input == username and pass_input == password:
        return f"Welcome, {username}! Login successful."
    else:
        return "Login failed. Please try again."

print(login())

import re

def validate_registration():
    username = input("Enter username: ")
    email = input("Enter email: ")
    password = input("Enter password: ")

    username_regex = r"^[a-zA-Z0-9_.-]{3,20}$"
    email_regex = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-z]{2,}$"
    password_regex = r"^(?=.*[A-Za-z])(?=.*\d)[A-Za-z\d@#$%^&+=]{6,}$"

    if not re.match(username_regex, username):
        print(" Invalid username (3-20 chars, letters/numbers/_/./- only)")
    elif not re.match(email_regex, email):
        print(" Invalid email format.")
    elif not re.match(password_regex, password):
        print(" Password must be at least 6 characters, include letters and numbers.")
    else:
        print(" Registration Successful!")

validate_registration()

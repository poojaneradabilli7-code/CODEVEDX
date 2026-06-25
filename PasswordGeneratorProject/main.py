import random
import string
def generate_password(length):

    characters = string.ascii_letters + string.digits + string.punctuation

    password = ""

    for i in range(length):
        password += random.choice(characters)

    return password
def check_strength(password):

    score = 0

    if len(password) >= 8:
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char.islower() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    if any(char in string.punctuation for char in password):
        score += 1

    if score <= 2:
        return "Weak"

    elif score <= 4:
        return "Medium"

    else:
        return "Strong"
while True:

    print("\n===== PASSWORD GENERATOR =====")
    print("1. Generate Password")
    print("2. Check Password Strength")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        length = int(input("Enter Password Length: "))

        password = generate_password(length)

        print("Generated Password:", password)

    elif choice == "2":

        password = input("Enter Password: ")

        strength = check_strength(password)

        print("Password Strength:", strength)

    elif choice == "3":

        print("Thank You")
        break

    else:

        print("Invalid Choice")
import random
import string


def generate_password(length):

    characters = string.ascii_letters + string.digits + string.punctuation

    password = ""

    for i in range(length):
        password += random.choice(characters)

    return password


def check_strength(password):

    score = 0

    if len(password) >= 8:
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char.islower() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    if any(char in string.punctuation for char in password):
        score += 1

    if score <= 2:
        return "Weak"

    elif score <= 4:
        return "Medium"

    else:
        return "Strong"


while True:

    print("\n===== PASSWORD GENERATOR =====")
    print("1. Generate Password")
    print("2. Check Password Strength")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        length = int(input("Enter Password Length: "))

        password = generate_password(length)

        print("Generated Password:", password)

    elif choice == "2":

        password = input("Enter Password: ")

        strength = check_strength(password)

        print("Password Strength:", strength)

    elif choice == "3":

        print("Thank You")
        break

    else:

        print("Invalid Choice")
import re
from typing import List

def check_password_strength(password: str) -> bool:
    errors: List[str] = []
    if len(password) < 8:
        errors.append("Password is too short")
    if not re.search("[a-z]", password):
        errors.append("Password should have at least one lowercase letter")
    if not re.search("[A-Z]", password):
        errors.append("Password should have at least one uppercase letter")
    if not re.search("[0-9]", password):
        errors.append("Password should have at least one digit")
    if not re.search("[^A-Za-z0-9]", password):
        errors.append("Password should have at least one special character")
    if len(errors) == 0:
        return True
    else:
        for error in errors:
            print(error)
        return False

def main():
    password = input("Enter password: ")
    if check_password_strength(password):
        print("Password is strong")
    else:
        print("Password is not strong")

def password_analyzer(password: str) -> dict:
    analysis = {
        "length": len(password),
        "lowercase": len(re.findall("[a-z]", password)),
        "uppercase": len(re.findall("[A-Z]", password)),
        "digits": len(re.findall("[0-9]", password)),
        "special_chars": len(re.findall("[^A-Za-z0-9]", password)),
    }
    return analysis

def analyze_password_strength(password: str) -> None:
    analysis = password_analyzer(password)
    print("Password analysis:")
    print(f"Length: {analysis['length']}")
    print(f"Lowercase letters: {analysis['lowercase']}")
    print(f"Uppercase letters: {analysis['uppercase']}")
    print(f"Digits: {analysis['digits']}")
    print(f"Special characters: {analysis['special_chars']}")

def generate_strong_password(length: int) -> str:
    import random
    import string
    password = "".join(random.choice(string.ascii_letters + string.digits + string.punctuation) for _ in range(length))
    return password

def passwordStrengthChecker():
    while True:
        print("1. Check password strength")
        print("2. Generate strong password")
        print("3. Analyze password")
        print("4. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            password = input("Enter password: ")
            check_password_strength(password)
        elif choice == "2":
            length = int(input("Enter password length: "))
            print(generate_strong_password(length))
        elif choice == "3":
            password = input("Enter password: ")
            analyze_password_strength(password)
        elif choice == "4":
            break
        else:
            print("Invalid choice")

passwordStrengthChecker()
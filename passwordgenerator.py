import random
import string

def generate_password(length):
    characters = (
        string.ascii_letters +   # a-z, A-Z
        string.digits +          # 0-9
        string.punctuation       # Special characters
    )

    password = ''.join(random.choice(characters) for _ in range(length))
    return password

# User input
length = int(input("Enter password length: "))

if length < 4:
    print("Password length should be at least 4.")
else:
    password = generate_password(length)
    print("Generated Password:", password)
import random
import string

def generate_password(length):
    # Define possible characters
    characters = string.ascii_letters + string.digits + string.punctuation
    # Generate random password
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

# Step 1: User Input
length = int(input("Enter the desired password length: "))

# Step 2: Generate Password
password = generate_password(length)

# Step 3: Display the Password
print("Generated Password:", password)

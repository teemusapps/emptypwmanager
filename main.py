import json
import random
import string

# Caesar cipher encryption and decryption functions (pre-implemented)
def caesar_encrypt(text, shift):
    encrypted_text = ""
    for char in text:
        if char.isalpha():
            shifted = ord(char) + shift
            if char.islower():
                if shifted > ord('z'):
                    shifted -= 26
            elif char.isupper():
                if shifted > ord('Z'):
                    shifted -= 26
            encrypted_text += chr(shifted)
        else:
            encrypted_text += char
    return encrypted_text

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

# Password strength checker function (optional)
def is_strong_password(password):
    length = len(password) >= 8
    upper = any(c.isupper() for c in password)
    lower = any(c.islower() for c in password)
    digit = any(c.isdigit() for c in password)
    special = any(c in string.punctuation for c in password)

    return all([length, upper, lower, digit, special])

# Password generator function (optional)
def generate_password(length=12):
    """
    Generate a random strong password of the specified length.
    """
    chars = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(chars) for _ in range(length))

# Initialize empty lists to store encrypted passwords, websites, and usernames
encrypted_passwords = []
websites = []
usernames = []

SHIFT = 3  # Caesar cipher shift

# Function to add a new password 
def add_password():
    website = input("Enter website: ")
    username = input("Enter username: ")

    choice = input("Do you want to generate a random password? (y/n): ")
    if choice.lower() == "y":
        password = generate_password()
        print(f"Generated password: {password}")
    else:
        password = input("Enter password: ")

    if not is_strong_password(password):
        print("Warning: Password is weak!")

    encrypted = caesar_encrypt(password, SHIFT)
    websites.append(website)
    usernames.append(username)
    encrypted_passwords.append(encrypted)
    print("Password added successfully!")

# Function to retrieve a password 
def get_password():
    website = input("Enter website to retrieve password: ")
    if website in websites:
        index = websites.index(website)
        username = usernames[index]
        encrypted = encrypted_passwords[index]
        decrypted = caesar_decrypt(encrypted, SHIFT)
        print(f"Website: {website}")
        print(f"Username: {username}")
        print(f"Password: {decrypted}")
    else:
        print("No password found for this website.")

# Function to save passwords to a JSON file 
def save_passwords():
    data = {
        "websites": websites,
        "usernames": usernames,
        "passwords": encrypted_passwords
    }
    with open("vault.txt", "w") as f:
        json.dump(data, f, indent=4)
    print("Passwords saved to vault.txt")

# Function to load passwords from a JSON file 
def load_passwords():
    global websites, usernames, encrypted_passwords
    try:
        with open("vault.txt", "r") as f:
            data = json.load(f)
            websites = data["websites"]
            usernames = data["usernames"]
            encrypted_passwords = data["passwords"]
        print("Passwords loaded successfully!")
    except FileNotFoundError:
        print("No vault file found. Starting fresh.")

# Main method
def main():
    while True:
        print("\nPassword Manager Menu:")
        print("1. Add Password")
        print("2. Get Password")
        print("3. Save Passwords")
        print("4. Load Passwords")
        print("5. Quit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            add_password()
        elif choice == "2":
            get_password()
        elif choice == "3":
            save_passwords()
        elif choice == "4":
            load_passwords()
        elif choice == "5":
            break
        else:
            print("Invalid choice. Please try again.")

# Execute the main function when the program is run
if __name__ == "__main__":
    main()


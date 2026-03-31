#password generator that combines letters, numbers, and symbols to create a strong password
import random
import string
def generate_password(length):
    if length < 8:
        raise ValueError("Password length should be at least 8 characters.")
    
    # Define the character sets
    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation
    
    # Ensure the password includes at least one character from each set
    password = [
        random.choice(letters),
        random.choice(digits),
        random.choice(symbols)
    ]
    
    # Fill the remaining length with a mix of all character sets
    all_characters = letters + digits + symbols
    password += random.choices(all_characters, k=length - 3)
    
    # Shuffle the password list to ensure randomness and convert to a string
    random.shuffle(password)
    return ''.join(password)
# Example usage
if __name__ == "__main__":
    try:
        length = int(input("Enter the desired password length (at least 8 characters): "))
        password = generate_password(length)
        print(f"Generated Password: {password}")
    except ValueError as e:
        print(e)

            
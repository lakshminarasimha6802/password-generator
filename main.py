import random
import string

def generate_password(length=12, use_digits=True, use_specials=True):
    # Define possible characters
    letters = string.ascii_letters
    digits = string.digits if use_digits else ""
    specials = "!@#$%^&*()-_=+[]{};:,.<>?" if use_specials else ""
    all_chars = letters + digits + specials

    if not all_chars:
        raise ValueError("No characters selected to generate password!")

    password = ''.join(random.choice(all_chars) for _ in range(length))
    return password

def main():
    print("\n🔐 Secure Password Generator\n")
    try:
        length = int(input("Enter password length (e.g., 12): "))
    except ValueError:
        print("Invalid input. Using default length 12.")
        length = 12

    use_digits = input("Include digits? (y/n): ").strip().lower() == 'y'
    use_specials = input("Include special characters? (y/n): ").strip().lower() == 'y'

    pwd = generate_password(length, use_digits, use_specials)
    print("\n✅ Generated Password:", pwd)
    print("\nCopy it somewhere safe!\n")

if __name__ == "__main__":
    main()

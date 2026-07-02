"""
main.py

Command-line interface for the Caesar Cipher Tool.
Allows a user to encrypt, decrypt, or brute-force crack a message.
"""

from caesar_cipher import caesar_encrypt, caesar_decrypt, brute_force_crack


def print_menu() -> None:
    print("\n===== Caesar Cipher Tool =====")
    print("1. Encrypt a message")
    print("2. Decrypt a message")
    print("3. Brute-force crack a message (educational)")
    print("4. Exit")


def get_shift() -> int:
    while True:
        try:
            return int(input("Enter shift value (e.g. 3): "))
        except ValueError:
            print("Please enter a valid whole number.")


def main() -> None:
    print("Welcome to the Caesar Cipher Tool!")

    while True:
        print_menu()
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            message = input("Enter the message to encrypt: ")
            shift = get_shift()
            print(f"\nEncrypted message: {caesar_encrypt(message, shift)}")

        elif choice == "2":
            message = input("Enter the message to decrypt: ")
            shift = get_shift()
            print(f"\nDecrypted message: {caesar_decrypt(message, shift)}")

        elif choice == "3":
            message = input("Enter the ciphertext to crack: ")
            brute_force_crack(message)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()

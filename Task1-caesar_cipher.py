"""
Task-01: Caesar Cipher
Encrypts and decrypts text using the Caesar Cipher algorithm.
"""


def caesar_encrypt(text: str, shift: int) -> str:
    result = []
    for char in text:
        if char.isupper():
            result.append(chr((ord(char) - 65 + shift) % 26 + 65))
        elif char.islower():
            result.append(chr((ord(char) - 97 + shift) % 26 + 97))
        else:
            result.append(char)
    return "".join(result)


def caesar_decrypt(text: str, shift: int) -> str:
    return caesar_encrypt(text, -shift)


def main():
    print("=== Caesar Cipher ===")
    while True:
        print("\n1. Encrypt\n2. Decrypt\n3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            message = input("Enter message to encrypt: ")
            shift = int(input("Enter shift value: "))
            print(f"Encrypted message: {caesar_encrypt(message, shift)}")
        elif choice == "2":
            message = input("Enter message to decrypt: ")
            shift = int(input("Enter shift value: "))
            print(f"Decrypted message: {caesar_decrypt(message, shift)}")
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option, try again.")


if __name__ == "__main__":
    main()

from auth import register_user, login_user
from ciphers import atbash_cipher, caesar_cipher, vigenere_cipher

def encryption_menu(username):
    print(f"\nWelcome, {username}!")

    while True:
        print("\n----- Encryption/Decryption Menu -----")
        print("1. Atbash Cipher")
        print("2. Caesar Cipher")
        print("3. Vigenère Cipher")
        print("4. Logout")

        choice = input("Choose an option: ")

        if choice == '1':
            text = input("Enter text to encrypt/decrypt using Atbash: ")
            print("Result:", atbash_cipher(text))

        elif choice == '2':
            text = input("Enter text: ")
            shift = int(input("Enter shift value: "))
            operation = input("Encrypt or Decrypt? (E/D): ").lower()
            encrypt = operation == 'e'
            print("Result:", caesar_cipher(text, shift, encrypt))

        elif choice == '3':
            text = input("Enter text: ")
            key = input("Enter keyword: ")
            operation = input("Encrypt or Decrypt? (E/D): ").lower()
            encrypt = operation == 'e'
            print("Result:", vigenere_cipher(text, key, encrypt))

        elif choice == '4':
            print("Logging out...")
            break

        else:
            print("Invalid option, please try again.")


def main():
    while True:
        print("\n----- Main Menu -----")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == '1':
            register_user()

        elif choice == '2':
            username = login_user()
            if username:
                encryption_menu(username)

        elif choice == '3':
            print("Exiting...")
            break

        else:
            print("Invalid option, please try again.")


if __name__ == "__main__":
    main()
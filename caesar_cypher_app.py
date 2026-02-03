def caesar_cipher(text, shift, mode):
    result = ""

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')

            if mode == "encrypt":
                new_char = chr((ord(char) - base + shift) % 26 + base)
            else: 
                new_char = chr((ord(char) - base - shift) % 26 + base)

            result += new_char
        else:
            result += char

    return result


def main():
    while True:
        print("\n=== Caesar is Ciphering ===")
        print("1. Encrypt")
        print("2. Decrypt")
        print("3. Exit")

        choice = input("Choose an option (1/2/3): ")

        if choice == "3":
            print("Goodbye!")
            break

        if choice not in ["1", "2"]:
            print("Invalid choice. Try again.")
            continue

        text = input("Enter the text: ")
        shift = int(input("Enter shift key (number): "))

        if choice == "1":
            result = caesar_cipher(text, shift, "encrypt")
            print("Encrypted text:", result)
        else:
            result = caesar_cipher(text, shift, "decrypt")
            print("Decrypted text:", result)


main()
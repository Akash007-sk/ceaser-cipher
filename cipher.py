def caesar_cipher(text, shift, mode):
    result = ""

    if mode == "decrypt":
        shift = -shift

    for char in text:

        if char.isupper():
            result += chr((ord(char) - 65 + shift) % 26 + 65)

        elif char.islower():
            result += chr((ord(char) - 97 + shift) % 26 + 97)

        else:
            result += char

    return result

print("=== Caesar Cipher Program ===")
print("1. Encrypt")
print("2. Decrypt")

choice = input("Enter your choice (1 or 2): ")

message = input("Enter the message: ")
shift = int(input("Enter the shift value: "))

if choice == "1":
    encrypted_text = caesar_cipher(message, shift, "encrypt")
    print("\nEncrypted Message:", encrypted_text)

elif choice == "2":
    decrypted_text = caesar_cipher(message, shift, "decrypt")
    print("\nDecrypted Message:", decrypted_text)

else:
    print("Invalid choice! Please select 1 or 2.")

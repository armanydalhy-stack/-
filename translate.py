import random
import string

# حروف انگلیسی
alphabet = list(string.ascii_lowercase)

# ساخت نگاشت تصادفی
shuffled = alphabet[:]
random.shuffle(shuffled)

encrypt_dict = dict(zip(alphabet, shuffled))
decrypt_dict = dict(zip(shuffled, alphabet))

def encrypt(text):
    result = ""
    for char in text.lower():
        if char in encrypt_dict:
            result += encrypt_dict[char]
        else:
            result += char
    return result

def decrypt(text):
    result = ""
    for char in text.lower():
        if char in decrypt_dict:
            result += decrypt_dict[char]
        else:
            result += char
    return result

# نمایش کلید
print("Encryption Key:")
for k, v in encrypt_dict.items():
    print(f"{k} -> {v}")

message = input("\nEnter English text: ")

encrypted = encrypt(message)
print("\nEncrypted:", encrypted)

decrypted = decrypt(encrypted)
print("Decrypted:", decrypted)

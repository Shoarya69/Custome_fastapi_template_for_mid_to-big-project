from encryption.utils import encrypt_data, decrypt_data

secret = encrypt_data("my_password")

print("Encrypted:", secret)

original = decrypt_data(secret)

print("Decrypted:", original)
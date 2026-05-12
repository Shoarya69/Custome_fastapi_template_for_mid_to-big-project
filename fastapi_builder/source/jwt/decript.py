from cryptography.fernet import Fernet
import json


enc = "d5Wxjyz2DSRJFqD54qMaY7C_x2OGD4CnogoKh7Y_H9s="

cipher = Fernet(enc.encode())

def decrypt_payload(enc_str: str) -> dict:
    decrypted_bytes = cipher.decrypt(enc_str.encode())
    return json.loads(decrypted_bytes.decode())

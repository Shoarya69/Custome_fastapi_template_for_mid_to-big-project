from cryptography.fernet import Fernet
import os

#### 
KEY_FILE = "secret.key"


def generate_key():
    """
    Generate encryption key and save it locally
    Run once per service
    """
    key = Fernet.generate_key()

    with open(KEY_FILE, "wb") as f:
        f.write(key)

    return key


def load_key():
    """
    Load existing key
    """
    if not os.path.exists(KEY_FILE):
        return generate_key()

    with open(KEY_FILE, "rb") as f:
        return f.read()


cipher = Fernet(load_key())


def encrypt_data(data: str) -> str:
    """
    Encrypt string data
    """
    encrypted = cipher.encrypt(data.encode())
    return encrypted.decode()


def decrypt_data(token: str) -> str:
    """
    Decrypt string data
    """
    decrypted = cipher.decrypt(token.encode())
    return decrypted.decode()
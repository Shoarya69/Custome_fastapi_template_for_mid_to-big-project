from cryptography.fernet import Fernet
import json


enc = "d5Wxjyz2DSRJFqD54qMaY7C_x2OGD4CnogoKh7Y_H9s="

SEC_key = enc.encode()
cipher = Fernet(SEC_key)

def Enc_playload(user_id: int,username : str, Type : str):
    data = {
    "user_id": user_id,
    "username": username,
    "Type": Type
    }

    encrypted_data = cipher.encrypt(
        json.dumps(data).encode()
    )

    return  encrypted_data.decode()

def Enc_playload_1(user_id: int, ip: str, user_agent):
    data = {
        "user_id": user_id,
        "ip": ip,
        "user_agent": user_agent
    }

    encrypted_data = cipher.encrypt(
        json.dumps(data).encode()
    )

    return  encrypted_data.decode()
import jwt

from datetime import datetime, timedelta
import uuid
from jwt.encript import Enc_playload, Enc_playload_1


algo ="HS256"
key ="9vj@XO=4EI7"

def Create_token(user_id: int, username: str,Type: str):
    if not user_id or not username:
        # print("Somting is wrong in api we can't find username and userid for tocken Creation")
        print("Somting is wrong in api we can't find username and userid for tocken Creation")
        return {"error": "either user_id or username is missing"}
    
    enc_key = Enc_playload(user_id, username,Type)

    now  = datetime.utcnow()
    expire = datetime.utcnow() + timedelta(hours=1)
    # print(now)
    playload = {
        "enc_key": enc_key,
        "Type_user": Type,
        "type": "Access",
        "iat": int(now.timestamp()),
        "exp": expire,
        "jti" : str(uuid.uuid4())
    }
    # print(playload["exp"])
    try:
        token = jwt.encode(playload,key,algorithm=algo)
        return token
    except Exception as e:
        print("Somting went wrong",exc_info=e)
        raise RuntimeError("JWT creation failed")

def Create_Refersh_token(user_id: int, username:str,Type: str,ip: str, user_agent: str):
    if not user_id:
        print("Somting is wrong in api we can't find username and userid for tocken Creation")
        return {"error": "either user_id or username is missing"}
    enc_key = Enc_playload(user_id, username,Type)
    enc_key_1 = Enc_playload_1(user_id, ip,user_agent)

    now  = datetime.utcnow()
    expire = datetime.utcnow() + timedelta(days=30)
    # print(now)
    playload = {
        "enc_key": enc_key,
        "enc_key_1": enc_key_1,
        "Type_user":Type,
        "type": "refresh",
        "iat": int(now.timestamp()),
        "exp": expire,
        "jti" : str(uuid.uuid4())
    }
    # print(playload["exp"])
    try:
        token = jwt.encode(playload,key,algorithm=algo)
        return token,playload['jti']
    except Exception as e:
        print("Somting went wrong",exc_info=e)
        raise RuntimeError("JWT creation failed")
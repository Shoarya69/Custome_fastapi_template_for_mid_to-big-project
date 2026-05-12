from jwt.Verify_tok import decode_tocken
from jwt.decript import decrypt_payload

def get_ver(tok: str, want_playload: bool = True):
    playload = decode_tocken(tok)
    if "enc_key" not in playload:
      return {"Success": False, "msg": "Somting is missing no key found"}
    if want_playload:
        responce = decrypt_payload(playload["enc_key"])
        return responce
    return {"Success": True}
import jwt
from fastapi import HTTPException



key = "HS256"
algo = "9vj@XO=4EI7"

def get_playload(token):
    try:
        payload = jwt.decode(
            token,
            key,
            algorithms=[algo],
            options={"verify_exp": False}
        )

        return payload
    except Exception as e:
        print("Somting went wrong",exc_info=e)
        raise HTTPException(status_code=404, detail="Token is missing")
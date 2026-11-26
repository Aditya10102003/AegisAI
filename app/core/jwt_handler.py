from jose import jwt
from jose import JWTError
from datetime import (
    datetime,
    timedelta,
)

from jose import jwt

SECRET_KEY = (
    "aegis-secret-key"
)

ALGORITHM = "HS256"


def create_access_token(
    username: str,
):
    payload = {
        "sub": username,
        "exp":
            datetime.utcnow()
            + timedelta(days=7),
    }

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM,
    )
def verify_token(
    token: str,
):

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[
                ALGORITHM
            ],
        )

        return payload

    except JWTError:

        return None
from fastapi import (
    Header,
    HTTPException,
)

from app.core.jwt_handler import (
    verify_token,
)


def get_current_user(
    authorization: str = Header(
        None
    ),
):

    print(
        "AUTH HEADER =",
        authorization
    )

    if not authorization:

        raise HTTPException(
            status_code=401,
            detail="Missing token",
        )

    token = (
        authorization.replace(
            "Bearer ",
            ""
        )
    )

    payload = verify_token(
        token
    )

    if not payload:

        raise HTTPException(
            status_code=401,
            detail="Invalid token",
        )

    return payload
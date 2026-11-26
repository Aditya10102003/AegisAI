from fastapi import APIRouter

from app.schemas.auth import (
    LoginRequest,
)

from app.core.database import (
    SessionLocal,
)

from app.models.user import User

from app.core.security import (
    verify_password,
)

from app.core.jwt_handler import (
    create_access_token,
)

router = APIRouter()

@router.post("/login")
def login(
    request: LoginRequest,
):
    db = SessionLocal()

    try:

        user = (
            db.query(User)
            .filter(
                User.username
                == request.username
            )
            .first()
        )

        if not user:

            return {
                "error":
                "Invalid credentials"
            }

        if not verify_password(
            request.password,
            user.password_hash,
        ):
            return {
                "error":
                "Invalid credentials"
            }

        token = (
            create_access_token(
                user.username
            )
        )

        return {
            "access_token":
                token,

            "role":
                user.role,
        }

    finally:

        db.close()
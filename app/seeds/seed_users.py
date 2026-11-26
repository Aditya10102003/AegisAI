import os
import sys

sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            "..",
            ".."
        )
    )
)
from app.core.database import (
    SessionLocal
)

from app.models.user import User

from app.core.security import (
    hash_password
)

db = SessionLocal()

user = User(
    username="admin",
    password_hash=
        hash_password(
            "Admin123!"
        ),
    role="ADMIN",
)

db.add(user)

db.commit()

print(
    "✅ Admin user created"
)
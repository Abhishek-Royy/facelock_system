from jose import jwt
from datetime import datetime
from datetime import timedelta

from config import (
    SECRET_KEY,
    ALGORITHM,
)


def create_access_token(email):

    payload = {
        "sub": email,
        "exp": datetime.utcnow()
        + timedelta(hours=24),
    }

    token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM,
    )

    return token
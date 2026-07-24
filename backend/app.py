from fastapi import FastAPI
from fastapi import Depends

from sqlalchemy.orm import Session
import requests

from database import (
    Base,
    engine,
    get_db,
)

from models import User

from schemas import (
    RegisterSchema,
    LoginSchema,
)

from auth import create_access_token

from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FaceLock API",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)


@app.get("/")
def home():

    return {
"message": "FaceLock API Running"
}


@app.post("/register")
def register(
    data: RegisterSchema,
    db: Session = Depends(get_db),
):

    response = requests.post(
        "http://face_service:8001/detect",
        # "http://localhost:8001/detect",
        json={
            "image": data.image
        }
    )

    result = response.json()

    if not result["success"]:

        return {
    "message":
        "Face Not Detected"
    }

    user = User(
        name=data.name,
        email=data.email,
        image=data.image,
    )

    db.add(user)
    db.commit()

    return {
    "message":
        "User Registered Successfully"
    }


@app.post("/login")
def login(
    data: LoginSchema,
    db: Session = Depends(get_db),
):

    # Call Face Service
    response = requests.post(
        "http://face_service:8001/detect",
        # "http://localhost:8001/detect",
        json={
            "image": data.image
        }
    )

    result = response.json()

    # Check if face exists
    if not result["success"]:
        return {
    "success": False,
    "message": "Face Not Detected"
}

# TEMPORARY MVP LOGIC:
    user = db.query(User).first()

    if not user:
        return {
    "success": False,
    "message": "User Not Found"
}

# Generate JWT Token
    token = create_access_token(
        user.email
)

# Return Login Response
    return {
    "success": True,
    "message": "Login Successful",
    "token": token,
    "user": {
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "image": user.image
    }
}





# from fastapi import FastAPI
# from fastapi import Depends

# from sqlalchemy.orm import Session
# import requests

# from database import (
#     Base,
#     engine,
#     get_db,
# )

# from models import User

# from schemas import (
#     RegisterSchema,
#     LoginSchema,
# )

# from auth import create_access_token

# from fastapi.middleware.cors import CORSMiddleware

# Base.metadata.create_all(bind=engine)

# app = FastAPI(
#     title="FaceLock API",
#     version="1.0.0",
# )

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://localhost:5173"],
#     allow_methods=["*"],
#     allow_headers=["*"],
#     allow_credentials=True,
# )


# @app.get("/")
# def home():

#     return {
# "message": "FaceLock API Running"
# }


# @app.post("/register")
# def register(
#     data: RegisterSchema,
#     db: Session = Depends(get_db),
# ):

#     response = requests.post(
#         "http://localhost:8001/detect",
#         json={
#             "image": data.image
#         }
#     )

#     result = response.json()

#     if not result["success"]:

#         return {
#     "message":
#         "Face Not Detected"
#     }

#     user = User(
#         name=data.name,
#         email=data.email,
#         image=data.image,
#     )

#     db.add(user)
#     db.commit()

#     return {
#     "message":
#         "User Registered Successfully"
#     }


# @app.post("/login")
# def login(
#     data: LoginSchema,
# ):

#     response = requests.post(
#         "http://localhost:8001/detect",
#         json={
#             "image": data.image
#         }
#     )

#     result = response.json()

#     if not result["success"]:

#         return {
#     "message":
#         "Face Not Detected"
#     }

#     token = create_access_token(
#         "user@gmail.com"
#     )

#     return {
#     "message":
#         "Login Successful",
#         "token": token,
#     }
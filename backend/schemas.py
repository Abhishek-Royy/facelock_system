from pydantic import BaseModel


class RegisterSchema(BaseModel):

    name: str
    email: str
    image: str


class LoginSchema(BaseModel):

    image: str
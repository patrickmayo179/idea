from pydantic import BaseModel
from typing import Optional
import hashlib
from datetime import datetime



class InputRequest(BaseModel):
    query: str


class IdeaResponse(BaseModel):
    result: str


class User(BaseModel):
    id: str
    firstname: str
    lastname: str
    email: str
    password_hash: str
    created_at: datetime


class SignupRequest(BaseModel):
    firstname: str
    lastname: str
    email: str
    password: str


class LoginRequest(BaseModel):
    email: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: str
    firstname: str
    lastname: str
    email: str


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def verify_password(password: str, hashed: str) -> bool:
    return hash_password(password) == hashed

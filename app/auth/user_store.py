import json
import os
from typing import Dict, Optional
from app.utils.models import User

USER_STORE_FILE = "app/auth/users.json"

def load_users() -> Dict[str, dict]:
    if os.path.exists(USER_STORE_FILE):
        with open(USER_STORE_FILE, 'r') as f:
            return json.load(f)
    return {}

def save_users(users: Dict[str, dict]):
    os.makedirs(os.path.dirname(USER_STORE_FILE), exist_ok=True)
    with open(USER_STORE_FILE, 'w') as f:
        json.dump(users, f, indent=4, default=str)

def add_user(user: User):
    users = load_users()
    users[user.email] = user.dict()
    save_users(users)

def get_user_by_email(email: str) -> Optional[User]:
    users = load_users()
    user_data = users.get(email)
    if user_data:
        return User(**user_data)
    return None

def email_exists(email: str) -> bool:
    users = load_users()
    return email in users
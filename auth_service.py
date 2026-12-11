import hashlib
import secrets

def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    digest = hashlib.sha256((salt + password).encode()).hexdigest()
    return f"{salt}:{digest}"

def register_user(email: str, password: str) -> dict:
    return {
        "email": email,
        "password_hash": hash_password(password),
        "status": "pending_verification"
    }

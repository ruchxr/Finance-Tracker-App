from ..extensions import bcrypt

def hash_password(password: str) -> str:
    hashed_password = bcrypt.generate_password_hash(password).decode("utf-8")
    return hashed_password

def verify_password(password: str, hashed_password: str) -> bool:
    return bcrypt.check_password_hash(hashed_password, password)
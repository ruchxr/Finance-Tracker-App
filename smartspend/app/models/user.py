from datetime import datetime
from app.extensions import db
from app.utils.security import hash_password, verify_password

class User(db.Model):
    __tablename__ = "users"
    
    id = db.Column(db.BigInteger, primary_key = True, autoincrement = True)
    email = db.Column(db.String(255), unique = True, nullable = False)
    password_hash = db.Column(db.String(1000), nullable = False)
    name = db.Column(db.String(255), nullable = True)
    timezone = db.Column(db.String(32), default = "UTC")
    created_at = db.Column(db.DateTime, default = datetime.utcnow)
    updated_at = db.Column(db.DateTime, default = datetime.utcnow)
    
    def set_password(raw_password: str) -> str:
        hashed_password = hash_password(raw_password)
        return hashed_password
    
    def check_password(self, raw_password: str):
        return verify_password(raw_password, self.password_hash)
    
    def __repr__(self):
        return f"<User {self.id}, {self.name}, {self.email}>"
from datetime import datetime
from app.extensions import db

class TokenBlocklist(db.Model):
    __tablename__ = "token_blocklist"
    id = db.Column(db.Integer, primary_key = True, autoincrement = True)
    jti = db.Column(db.String(36), nullable = False, index = True)
    created_at = db.Column(db.DateTime, default = datetime.utcnow, nullable = False)
    user_id = db.Column(db.String(36), nullable= True)
from ..extensions import db
from datetime import datetime

class Account(db.Model):
    __tablename__ = 'accounts'
    
    id = db.Column(db.BigInteger, primary_key = True, autoincrement = True)
    user_id = db.Column(db.BigInteger, db.ForeignKey("users.id"), nullable = False)
    name = db.Column(db.String(255), nullable = False)
    institution = db.Column(db.String(255), nullable = True)
    type = db.Column(db.String(32), nullable = False, default = 'checking')
    currency = db.Column(db.String(8), nullable = False, default = 'INR')
    current_balance = db.Column(db.Numeric(14, 2), default = 0)
    created_at = db.Column(db.DateTime, default = datetime.utcnow)
    
    def __repr__(self):
        return f"<Account {self.name}: {self.current_balance}>"

from ..extensions import db
from datetime import datetime

class Budget(db.Model):
    __tablename__ = 'budgets'
    
    id = db.Column(db.Integer, primary_key = True)
    category = db.Column(db.String(50), nullable = False)
    limit = db.Column(db.Float, nullable = False)
    spent = db.Column(db.Float, default = 0.0)
    created_at = db.Column(db.DateTime, default = datetime.utcnow)
    
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable = False)
    account_id = db.Column(db.Integer, db.ForeignKey("accounts.id"), nullable = False)
    
    user = db.relationship("User", backref = "budgets")
    account = db.relationship("Account", backref = "budgets")   
    
    def apply_transaction(self, amount):
        self.spent += amount
    
    def __repr__(self):
        return f"<Budget {self.category}: {self.amount}>"
from datetime import datetime 
from  ..extensions import db

class Transaction(db.Model):
    __tablename__ = 'transactions'
    
    id = db.Column(db.BigInteger, primary_key = True)
    type = db.Column(db.String(20), nullable = False)
    amount = db.Column(db.Float, nullable = False)
    description = db.Column(db.String(1000), default = ' ')
    category = db.Column(db.String(50), nullable = True)
    created_at = db.Column(db.DateTime, default = datetime.utcnow)
    
    account_id = db.Column(db.BigInteger, db.ForeignKey('accounts.id'))
    user_id = db.Column(db.BigInteger, db.ForeignKey('users.id'))
    budget_id = db.Column(db.BigInteger, db.ForeignKey('budgets.id'))
    
    account = db.relationship('Account', backref = 'transactions', lazy = True)
    budget = db.relationship('Budget', backref = 'transactions', lazy = True)   
    
    def __repr__(self):
        return f"<Transaction {self.type}: {self.amount}>"
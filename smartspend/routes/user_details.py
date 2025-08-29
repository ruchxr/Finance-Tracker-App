from flask import Blueprint, request, jsonify, render_template
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.user import User
from app.models.account import Account
from app.models.budget import Budget
from app.models.transaction import Transaction
    
user_details_bp = Blueprint('user_details', __name__, url_prefix='/account', template_folder='templates')

@user_details_bp.route('/details', methods = ['GET', 'POST'])
@jwt_required()
def user_details():
    user_id = int(get_jwt_identity())
    
    user = User.query.filter_by(id = user_id).first()
    
    if user:
        accounts = Account.query.filter_by(user_id = user_id).all()
        budgets = Budget.query.filter_by(user_id = user_id).all()
        transactions = Transaction.query.filter_by(user_id = user_id).order_by(Transaction.created_at.desc()).limit(2)
        
        return render_template('user_details.html', user = user, 
                                                    accounts = accounts, 
                                                    budgets = budgets, 
                                                    transactions = transactions, 
                                                    is_logged_in = True)
    
    
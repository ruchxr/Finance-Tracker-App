from flask import Blueprint, request, jsonify, render_template, redirect, url_for
from flask_jwt_extended import get_jwt_identity, jwt_required, verify_jwt_in_request
from app.models.user import User
from app.models.account import Account
from datetime import datetime
from app.models.transaction import Transaction
from app.models.budget import Budget
from app.utils.alerts import check_budget_alert
from app.utils.quotes import generate_quote

home_bp = Blueprint('home', __name__, url_prefix='/')

@home_bp.route('/', methods = ['GET'])
def main_page():
    return redirect(url_for('auth.login'))

@home_bp.route('/home', methods=['GET'])
@jwt_required()
def home():
    user_id = int(get_jwt_identity())
    user = User.query.filter_by(id = user_id).first()

    accounts = Account.query.filter_by(user_id = user.id).all()
    
    total_balance = sum(a.current_balance for a in accounts) if accounts else 0.0
    
    current_month = datetime.now().month
    current_year = datetime.now().year
    date_string = datetime.strptime(str(current_year)+ '-' + str(current_month) + '-' + '01 00:00:00', "%Y-%m-%d %H:%M:%S")
    transactions = Transaction.query.filter(Transaction.user_id == user.id).filter(Transaction.created_at >= date_string).filter(Transaction.type != "Income").all()
    
    spent_in_month = sum(t.amount for t in transactions) if transactions else 0.0
    
    budgets = Budget.query.filter_by(user_id = user_id)
    monthly_budget = budgets.filter(Budget.created_at >= date_string).all()
    
    budget_this_month = sum(b.limit for b in monthly_budget) if monthly_budget else 0.0
    
    all_transactions = Transaction.query.filter(Transaction.user_id == user.id).limit(5)
    
    alerts = check_budget_alert(user_id)
    random_quote = generate_quote()
    
    if user:
        return render_template('home.html', 
                               user = user, 
                               is_logged_in = True, 
                               total_balance = total_balance, 
                               spent_in_month = spent_in_month, 
                               active_budgets = budgets.limit(2),
                               budget_this_month = budget_this_month,
                               all_transactions = all_transactions,
                               accounts = accounts,
                               alerts = alerts if len(alerts) > 0 else None,
                               quote = random_quote,
                               len_all_transactions = 7)
    else:
        return redirect(url_for('auth.login'))
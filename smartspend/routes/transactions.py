from flask import Blueprint, jsonify, request, redirect, url_for, render_template, flash
from app.extensions import db
from app.models.transaction import Transaction
from app.models.account import Account
from app.models.budget import Budget
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.forms.transaction import TransactionForm
from app.models.user import User

transactions_bp = Blueprint("transactions", __name__, url_prefix='/transactions')

@transactions_bp.route('/all_transactions', methods = ['GET', 'POST'])
@jwt_required()
def all_transactions():
    user_id = int(get_jwt_identity())
    user = User.query.filter_by(id = user_id).first()
    
    page = request.args.get('page', 1, type=int)
    
    transactions = Transaction.query.filter_by(user_id = user_id)\
                                    .order_by(Transaction.created_at.desc())\
                                    .paginate(page=page, per_page=5)
    
    return render_template('all_transactions.html', 
                           user = user, 
                           is_logged_in = True,
                           transactions = transactions)

@transactions_bp.route('/', methods=['GET', 'POST'])
@jwt_required()
def create_transaction():
    user_id = int(get_jwt_identity())
    user = User.query.filter_by(id = user_id).first()

    def user_accounts():
        return Account.query.filter_by(user_id=user_id).all()

    form = TransactionForm()
    form.account.query_factory = user_accounts

    if form.validate_on_submit():
        type = dict(form.type.choices).get(form.type.data)  
        amount = form.amount.data
        description = form.description.data
        account = form.account.data

        # Only fetch category and budget for Expense
        category = None
        budget = None
        if type != "Income":
            category = dict(form.category.choices).get(form.category.data)
            budget = Budget.query.filter_by(category=category, account_id=account.id).first()
            if budget is None and type != "Income":
                print("Type is ", type)
                flash(f'You have not created a {category} budget. Please create one!', 'info')
                return redirect(url_for('transactions.create_transaction', is_logged_in = True, user=user))

        # Create transaction
        if type == "Income":
            new_transaction = Transaction(
                user_id=user_id,
                account_id=account.id,
                type=type,
                amount=amount,
                category="Salary Credited",
                description=description
            )
            account.current_balance += amount
        else:  
            new_transaction = Transaction(
                user_id=user_id,
                account_id=account.id,
                type=type,
                amount=amount,
                category=category,
                description=description,
                budget_id=budget.id
            )
            account.current_balance -= amount
            budget.apply_transaction(amount)

        db.session.add(new_transaction)
        db.session.commit()

        flash("Transaction created successfully!", "success")
        return redirect(url_for('user_details.user_details'))

    return render_template('transaction_creation.html', form=form, is_logged_in = True, user = user)
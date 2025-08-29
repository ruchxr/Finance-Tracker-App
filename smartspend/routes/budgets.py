from flask import Blueprint, jsonify, request, url_for, redirect, render_template
from app.extensions import db
from app.models.budget import Budget
from flask_jwt_extended import get_jwt_identity, jwt_required
from app.forms.budget import BudgetForm
from app.models.account import Account
from app.models.user import User

budgets_bp = Blueprint("budgets", __name__, url_prefix='/')

@budgets_bp.route('/budgets', methods=['GET','POST'])
@jwt_required()
def create_budget():
    user_id = int(get_jwt_identity())
    user = User.query.filter_by(id = user_id).first()
    
    def user_accounts():
        accounts = Account.query.filter_by(user_id = user_id).all()
        return accounts
        
    form = BudgetForm()
    form.account.query_factory = user_accounts
    
    if form.validate_on_submit():
        category = dict(form.category.choices).get(form.category.data)
        limit = form.limit.data
        account = form.account.data
        
        new_budget = Budget(
            category = category,
            limit = limit,
            account_id = account.id,
            user_id = user_id
        )
        
        db.session.add(new_budget)
        db.session.commit()
        
        return redirect(url_for('user_details.user_details', is_logged_in = True, user = user))
    
    return render_template('budget_creation.html', form = form, is_logged_in = True, user = user)
    
@budgets_bp.route('/budgets/<int:budget_id>', methods = ['PUT'])
@jwt_required()
def update_budget(budget_id):
    budget = Budget.query.filter_by(id = budget_id).first()
    data = request.get_json() or {}
    
    budget.spent = data.get('spent', budget.spent)
    
    db.session.commit()
    
    return jsonify({"message": "Budget updated successfully"})

@budgets_bp.route('/budgets/<int:budget_id>', methods=['DELETE'])
@jwt_required()
def delete_budget(budget_id):
    budget = Budget.query.get(id = budget_id).first()
    
    db.session.delete(budget)
    db.session.commit()
    
    return jsonify({"message": "Budget deleted successfully"})
from flask import Blueprint, redirect, url_for, render_template
from app.extensions import db
from app.models.account import Account
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.forms.account import AccountForm
from app.models.user import User

accounts_bp = Blueprint('accounts', __name__, url_prefix='/', template_folder='templates')

@accounts_bp.route('/accounts', methods=['GET','POST'])
@jwt_required()
def create_account():
    form = AccountForm()
    user_id = int(get_jwt_identity())
    user = User.query.filter_by(id = user_id).first()
    
    if form.validate_on_submit():
        name = form.name.data
        balance = 0
        type = dict(form.type.choices).get(form.type.data)
        print(form.type.choices)
        print(form.type.data)
        new_account = Account(name=name, current_balance=balance, user_id=user_id, type = type)
        
        db.session.add(new_account)
        db.session.commit()
        
        return redirect(url_for('user_details.user_details'))
    
    return render_template('account_creation.html', form=form, is_logged_in = True, user = user)

    
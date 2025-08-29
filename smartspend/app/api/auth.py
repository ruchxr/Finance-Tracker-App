from flask import Blueprint, request, jsonify, render_template, flash, redirect, url_for
from app.extensions import db
from app.models.user import User
from flask_jwt_extended import create_access_token, create_refresh_token, jwt_required, get_jwt_identity, get_jwt, set_access_cookies, set_refresh_cookies, unset_jwt_cookies
from app.models.token_blocklist import TokenBlocklist
from app.forms.registration import RegistrationForm
from app.forms.login import LoginForm
import time

bp = Blueprint("auth", __name__, url_prefix="/auth", template_folder='templates')

@bp.route('/register', methods = ['GET','POST'])
def register():
    form = RegistrationForm()
    
    if form.validate_on_submit():
        email = form.email.data
        password = form.password.data
        name = form.name.data
        
        if User.query.filter_by(name = name).first():
            flash(f"Username already exists. Please choose another username", 'info')
            return redirect(url_for('auth.register'))
        
        if User.query.filter_by(email = email).first():
            flash(f"Email has already been registered. Please log in or create another account", 'danger')
            return redirect(url_for('auth.register'))
        
        hashed_password = User.set_password(password)
        user = User(email = email, password_hash = hashed_password, name = name)
        
        db.session.add(user)
        db.session.commit()
        
        flash(f'User has been registered successfully! Please log in.', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('register.html', form=form)

@bp.route('/login', methods = ['GET','POST'])
def login():
    form = LoginForm()
    
    if form.validate_on_submit():
        email = form.email.data
        password = form.password.data
        
        if not email or not password:
            flash ("Please enter your email and password to log in", 'danger')
            return render_template('login.html', form=form)
        
        user = User.query.filter_by(email = email).first()
        
        if user is None:
            flash(f'Account does not exist. Please create one and then log in', 'warning')
            return redirect(url_for('auth.login'))
        
        if user and user.check_password(password):
            access_token = create_access_token(identity = str(user.id))
            refresh_token = create_refresh_token(identity = str(user.id))
            
            response = redirect(url_for('home.home'))
            set_access_cookies(response, access_token)
            set_refresh_cookies(response, refresh_token)
            
            return response
        else:
            flash(f'Incorrect password. Please log in again.')
            return render_template('login.html', form=form)
    
    return render_template('login.html', form=form)
    
@bp.route('/refresh', methods=['POST'])
@jwt_required(refresh=True)
def refresh_token():
    user_id = int(get_jwt_identity())
    new_access = create_access_token(identity=str(user_id))
    return jsonify({"access_token": new_access}), 200

@bp.route('/logout', methods=['GET', 'POST'])
@jwt_required()
def logout():
    response = redirect(url_for('auth.login'))
    unset_jwt_cookies(response)
    
    return response
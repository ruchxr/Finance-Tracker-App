from flask import Flask, jsonify, render_template
from .config import DevelopmentConfig
from app.api.auth import bp as auth_bp
from routes.accounts import accounts_bp
from routes.budgets import budgets_bp
from routes.transactions import transactions_bp
from routes.reports import reports_bp
from routes.user_details import user_details_bp
from routes.home import home_bp
from routes.dashboards import dashboard_bp
from .extensions import db, migrate, jwt
from .models import transaction, user, account, token_blocklist
import dash
from dash import dcc, html

def create_app():
    app = Flask(__name__, template_folder='templates')
    app.config.from_object(DevelopmentConfig)
    
    db.init_app(app)
    migrate.init_app(app,db)
    jwt.init_app(app)
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(accounts_bp)
    app.register_blueprint(budgets_bp)
    app.register_blueprint(transactions_bp)
    app.register_blueprint(reports_bp)
    app.register_blueprint(home_bp)
    app.register_blueprint(user_details_bp)
    app.register_blueprint(dashboard_bp)
    
    return app
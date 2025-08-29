import dash
from dash import dcc, html
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from flask import Blueprint, render_template, url_for, request, redirect
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.user import User
from app.models.budget import Budget
from app.models.transaction import Transaction
from app.extensions import db
import matplotlib.pyplot as plt
from datetime import datetime

dashboard_bp = Blueprint('dashboards', __name__, url_prefix='/')

@dashboard_bp.route('/dashboards')
@jwt_required()
def create_dashboard():
    user_id = int(get_jwt_identity())
    user = User.query.filter_by(id = user_id).first()
    
    income_data = Transaction.query.filter_by(user_id = user_id).filter(Transaction.type == 'Income').all()
    expense_data = Transaction.query.filter_by(user_id = user_id).filter(Transaction.type == 'Expense').all()
    
    total_income_transactions = sum(t.amount for t in income_data)
    total_expense_transactions = sum(t.amount for t in expense_data)
    
    category_data = db.session.query(Transaction.category, db.func.sum(Transaction.amount)).filter_by(user_id = user_id).group_by(Transaction.category).all()
    
    categories = [c[0] for c in category_data]
    category_totals = [c[1] for c in category_data]
    
    chart_html = create_donut_chart_income_expense(total_income_transactions, total_expense_transactions)
    category_chart_html = create_categorical_data(categories, category_totals)
    
    current_date = get_current_date()
    budget_summary = (
        db.session.query(
            Budget.category,
            Budget.limit,
            db.func.sum(Budget.spent).label("total_spent")
        )
        .filter(Budget.created_at >= current_date)  
        .group_by(Budget.category, Budget.limit)
        .all()
    )
    
    budget_chart_html = create_budget_chart_(budget_summary)
    
    return render_template(
        'dashboard.html',
        user = user,
        is_logged_in = True,
        chart_html = chart_html,
        category_chart_html = category_chart_html,
        budget_chart_html = budget_chart_html
    )
    
def create_budget_chart_(budget_summary):
    categories = [b[0] for b in budget_summary]  
    limits = [b[1] for b in budget_summary]      
    spent = [b[2] for b in budget_summary]       

    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=categories,
        y=limits,
        name="Limit",
        marker_color="white"
    ))

    fig.add_trace(go.Bar(
        x=categories,
        y=spent,
        name="Spent",
        marker_color="#7dd3fc"
    ))

    fig.update_layout(
    barmode="group",
    title=dict(
        text="Budget vs Spent by Category",
        x=0.5,  
        font=dict(size=24, color="white")  
    ),
    xaxis_title="Category",
    yaxis_title="Amount",
    paper_bgcolor="black",
    plot_bgcolor="black",
    font=dict(color="white"), 
    height=500,
    )


    return fig.to_html(full_html=False, include_plotlyjs='cdn', config={'displayModeBar': False})


def get_current_date():
    year = datetime.now().year
    month = datetime.now().month
    
    starting_time = datetime(year, month, 1, 0, 0, 0)
    return starting_time

def create_categorical_data(categories, category_totals):
    values = category_totals
    palette = ["#a7d8f5", "#7dd3fc", "white", "blue"]  

    fig = go.Figure(data=[go.Pie(
        labels=categories,
        values=values,
        hole=0.35,
        marker=dict(colors=[palette[i % len(palette)] for i in range(len(categories))]),
        textinfo="label+percent",
        insidetextfont=dict(color="black")  
    )])

    fig.update_layout(
        title="Categorical Expenditure",
        paper_bgcolor="black",
        plot_bgcolor="black",
        font=dict(color="white", size=16),
        margin=dict(t=50, b=50, l=50, r=50),
        legend=dict(orientation="h", y=-0.2, x=0.3)
    )

    return fig.to_html(full_html=False, include_plotlyjs='cdn', config={'displayModeBar': False})


def create_donut_chart_income_expense(total_income_transactions, total_expense_transactions):
    categories = ['Income', 'Expense']
    values = [total_income_transactions, total_expense_transactions]

    fig = go.Figure(data=[go.Pie(
        labels=categories,
        values=values,
        hole=0.35,
        marker=dict(colors=["#a7d8f5", "white"]), 
        textinfo="label+percent",
        insidetextfont=dict(color="black")
    )])

    fig.update_layout(
        title = 'Income vs Expense',
        paper_bgcolor="black",
        plot_bgcolor="black",
        font=dict(color="white", size=16),
        margin=dict(t=50, b=50, l=50, r=50),
        legend=dict(orientation="h", y=-0.2, x=0.3)
    )

    return fig.to_html(full_html=False, include_plotlyjs='cdn', config={'displayModeBar': False})

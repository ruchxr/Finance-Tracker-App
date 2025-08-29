from flask import Blueprint, jsonify, request
from flask_jwt_extended import get_jwt_identity, jwt_required
from app.extensions import db
from app.models.transaction import Transaction
from sqlalchemy import func

reports_bp = Blueprint('reports', __name__, url_prefix='/')

@reports_bp.route('/spending_by_category', methods = ['GET'])
@jwt_required()
def spending_by_category():
    user_id = int(get_jwt_identity())
    
    results = db.session.query(
        Transaction.category, 
        func.sum(Transaction.amount).label('total_spent')
    ).filter_by(user_id = user_id, type = 'expense').group_by(Transaction.category).all()
    
    data = [{"category": r[0], "total_spent": r[1]} for r in results]
    return jsonify(data), 200

@reports_bp.route('/monthly_report', methods=['GET'])
@jwt_required()
def monthly_report():
    user_id = int(get_jwt_identity())
    month = request.args.get('month')  

    if not month:
        return jsonify({"error": "Please provide month in YYYY-MM format"}), 400

    try:
        year, month_num = map(int, month.split("-"))
    except ValueError:
        return jsonify({"error": "Invalid month format, use YYYY-MM"}), 400

    results = db.session.query(
        func.extract('year', Transaction.created_at).label("year"),
        func.extract('month', Transaction.created_at).label("month"),
        func.sum(Transaction.amount).label("total"),
        Transaction.type
    ).filter(
        Transaction.user_id == user_id,
        func.extract('year', Transaction.created_at) == year,
        func.extract('month', Transaction.created_at) == month_num
    ).group_by("year", "month", Transaction.type).all()

    income, expense = 0, 0
    for r in results:
        if r.type == "income":
            income = r.total or 0
        elif r.type == "expense":
            expense = r.total or 0

    report = {
        "month": f"{year}-{str(month_num).zfill(2)}",
        "income": income,
        "expense": expense,
        "net": income - expense
    }

    return jsonify(report), 200

@reports_bp.route('/balance_over_time', methods=['GET'])
@jwt_required()
def balance_over_time():
    user_id = get_jwt_identity()

    results = db.session.query(
        func.to_char(Transaction.created_at, 'YYYY-MM').label("month"),
        func.sum(Transaction.amount).label("total"),
        Transaction.type
    ).filter_by(user_id=user_id) \
     .group_by("month", Transaction.type) \
     .order_by("month") \
     .all()

    timeline = {}
    for month, total, t_type in results:
        if month not in timeline:
            timeline[month] = {"income": 0, "expense": 0}
        timeline[month][t_type] += float(total) 

    data = [
        {"month": m, **vals, "net": vals["income"] - vals["expense"]}
        for m, vals in timeline.items()
    ]

    return jsonify(data), 200


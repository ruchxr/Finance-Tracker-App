import math
from app.models.budget import Budget

def check_budget_alert(user_id):
    all_budgets = Budget.query.filter_by(user_id=user_id).all()
    alert = []

    for budget in all_budgets:
        amount_spent = budget.spent
        amount_limit = budget.limit

        if amount_spent >= amount_limit * 0.8:
            alert_dict = {
                "percentage": math.ceil((amount_spent / amount_limit) * 100),
                "category": budget.category
            }
            alert.append(alert_dict)

    return alert

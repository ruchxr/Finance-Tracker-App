from flask_wtf import FlaskForm
from wtforms import IntegerField, SelectField, SubmitField
from wtforms_sqlalchemy.fields import QuerySelectField
from wtforms.validators import InputRequired
from app.models.account import Account

class BudgetForm(FlaskForm):
    category = SelectField('Category Name',
                           choices=[
                               ('1', 'Food'),
                               ('2', 'Rent'),
                               ('3', 'Savings'),
                               ('4', 'Loans/EMI'),
                               ('5', 'Miscellaneous')
                           ], default= '1')
    limit = IntegerField('Budget Limit')
    account = QuerySelectField(
        "Choose Account",
        query_factory=lambda: [],
        allow_blank=False,
        get_label = "name",
        render_kw = {"class": "form-select form-select-lg stylish-dropdown"}
    )
    submit = SubmitField('Add budget')
    
    
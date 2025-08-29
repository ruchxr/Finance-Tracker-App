from flask_wtf import FlaskForm
from wtforms import IntegerField, SelectField, SubmitField, TextAreaField
from wtforms_sqlalchemy.fields import QuerySelectField
from wtforms.validators import InputRequired
from app.models.account import Account

class TransactionForm(FlaskForm):
    type = SelectField("Choose type of transaction",
                       choices=[
                           ('1', 'Income'),
                           ('2', 'Expense')
                       ])
    amount = IntegerField("Amount", validators=[InputRequired()])
    category = SelectField('Category Name',
                           choices=[
                               ('1', 'Food'),
                               ('2', 'Rent'),
                               ('3', 'Savings'),
                               ('4', 'Loans/EMI'),
                               ('5', 'Miscellaneous'),
                               ('6', 'Salary Credited')
                           ], default= '1')
    account = QuerySelectField('Choose account',
                                  query_factory=lambda: [],
                                  allow_blank=False,
                                  get_label="name")
    description = TextAreaField("Description/Comment")
    submit = SubmitField("Add transaction")
    
    
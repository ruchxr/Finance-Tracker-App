from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, SubmitField
from wtforms.validators import InputRequired

class AccountForm(FlaskForm):
    name = StringField("Account Name", validators=[InputRequired()])
    type = SelectField(
        'Choose account type',
        choices = [('1', 'Savings'), ('2', 'Current')],
        default='1'
    )
    submit = SubmitField('Add account')
    
    
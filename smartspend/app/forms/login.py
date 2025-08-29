from flask_wtf import FlaskForm
from wtforms import EmailField, StringField, SubmitField, IntegerField, FileField, DateTimeField, PasswordField, ValidationError
from wtforms.validators import InputRequired, DataRequired, Length, EqualTo
from app.models.user import User

class LoginForm(FlaskForm):
    email = EmailField("Email", validators=[DataRequired(), Length(min=4, max=30)])
    password = PasswordField("Password", validators=[DataRequired(), Length(min=4, max=30)])
    submit = SubmitField("Sign In")
    

    
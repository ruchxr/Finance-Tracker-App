from flask_wtf import FlaskForm
from wtforms import EmailField, StringField, SubmitField, IntegerField, FileField, DateTimeField, PasswordField, ValidationError
from wtforms.validators import InputRequired, DataRequired, Length, EqualTo
from app.models.user import User

class RegistrationForm(FlaskForm):
    email = EmailField("Email", validators=[DataRequired(), Length(min=4, max=30)])
    password = PasswordField("Password", validators=[DataRequired(), Length(min=4, max=30)])
    confirm_password = PasswordField("Confirm Password", validators=[
        DataRequired(), 
        EqualTo("password", message="Passwords must match")
        ])
    name = StringField("Username", validators=[DataRequired()])
    submit = SubmitField("Register")
    
    def validate_name(self, name):
        if " " in name.data:
            raise ValidationError("Username cannot contain spaces.")
        
        user = User.query.filter_by(name = name.data).first()
        if user:
            raise ValidationError("Username already exists. Please choose a different one")
        
        

    
from datetime import datetime
from datetime import date

from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    PasswordField,
    SubmitField,
    DateField,
    FloatField,
    SelectField
)
from wtforms.validators import DataRequired, Email, EqualTo, Length, NumberRange
class RegisterForm(FlaskForm):
    username = StringField('Username')
    email = StringField('Email')
    password = PasswordField('Password')

class ApplicationForm(FlaskForm):
    Name = StringField('Full Name', validators=[DataRequired(), Length(min=2, max=50)])
    Mobile_Number = StringField('Mobile Number', validators=[DataRequired(), Length(min=10, max=10)])
    Address = StringField('Address', validators=[DataRequired(), Length(min=5, max=100)])
    Gender = StringField('Gender', validators=[DataRequired()])
    Blood_Group = StringField('Blood Group', validators=[DataRequired()])

class LoginForm(FlaskForm):
    username = StringField(
        'Username',
        validators=[DataRequired()]
    )

    password = PasswordField(
        'Password',
        validators=[DataRequired()]

    )
class AdminLoginForm(FlaskForm):

    username = StringField(
        'Administrator Username',
        validators=[DataRequired()]
    )

    password = PasswordField(
        'Administrator Password',
        validators=[DataRequired()]
    )
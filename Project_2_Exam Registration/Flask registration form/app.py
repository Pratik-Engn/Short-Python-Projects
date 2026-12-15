from flask import Flask, render_template, request, redirect, url_for
from wtforms import Form, StringField, PasswordField, validators
from flask_wtf import FlaskForm
from werkzerk.security import generate_password_hash, check_password_hash
from wtforms.validators import DataRequired, Email, Length
import email_validator
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)
app.config['SECRET_KEY'] = '98dfb080984da720de5ca370563bea2d442eb89ca6690a6d6cbd220cfd0961d2'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'

db = SQLAlchemy(app)

class RegisteruserFlaskForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=2, max=20)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6, max=20)])

class user(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(60), nullable=False)

class registrationform(Form):
    Name = StringField('Name', [validators.Length(min=1, max=50)])
    Mobile_Number = StringField('Mobile', [validators.Length(min=10, max=10)])
    Address = StringField('Address', [validators.Length(min=1, max=100)])
    Gender = StringField('Gender', [validators.Length(min=1, max=10)])
    BloodGroup = StringField('Blood Group', [validators.Length(min=1, max=5)])
    
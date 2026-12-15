from flask import Flask, flash, render_template, request, redirect, session, url_for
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

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True)
    email = db.Column(db.String(120), unique=True)
    password = db.Column(db.String(255))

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

class Application(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), unique=False, nullable=False)


    Name = db.Column(db.String(50), nullable=False)
    Mobile_Number = db.Column(db.String(10), nullable=False)
    Address = db.Column(db.String(100), nullable=False)
    Gender = db.Column(db.String(10), nullable=False)
    Blood_Group = db.Column(db.String(5), nullable=False)

def __str__(self):
    return f'<Application {self.Name}>'

def check_user_logged_in():
    if 'user_id' not in session:
        return redirect(url_for('login'))


@app.route('/')
def home():
    flash("Forms of liability!", "Success")
    return render_template('home.html')


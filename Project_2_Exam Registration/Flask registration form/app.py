from flask import Flask, flash, render_template, request, redirect, session, url_for
from wtforms import Form, StringField, PasswordField, validators
from flask_wtf import FlaskForm
from werkzeug.security import generate_password_hash, check_password_hash
from wtforms.validators import DataRequired, Email, Length
import email_validator
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import inspect
from forms import RegisterForm, ApplicationForm,LoginForm,AdminLoginForm
from flask_wtf.csrf import CSRFProtect
app = Flask(__name__)
csrf = CSRFProtect(app)
app.config['SECRET_KEY'] = '98dfb080984da720de5ca370563bea2d442eb89ca6690a6d6cbd220cfd0961d2'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'

db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True)
    email = db.Column(db.String(120), unique=True)
    password = db.Column(db.String(255))

class Admin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True)
    password = db.Column(db.String(255))


class Application(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey('user.id'),
        unique=True,
        nullable=False
    )

    Name = db.Column(db.String(50), nullable=False)
    Mobile_Number = db.Column(db.String(10), nullable=False)
    Address = db.Column(db.String(100), nullable=False)
    Gender = db.Column(db.String(10), nullable=False)
    Blood_Group = db.Column(db.String(5), nullable=False)

    status = db.Column(
        db.String(20),
        default='Pending',
        nullable=False
    )

    reviewed_at = db.Column(db.DateTime,nullable=True)

    reviewed_by = db.Column(db.Integer,db.ForeignKey('admin.id'),nullable=True)


    def __str__(self):
      return f'<Application {self.Name}>'

def check_user_logged_in():
    if 'user_id' not in session:
        return redirect(url_for('login'))


@app.route('/')
def home():
    flash("Forms of liability!", "Success")
    return render_template('home.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()

    if form.validate_on_submit():

        username = form.username.data
        email = form.email.data
        password = form.password.data

        existing_user = User.query.filter(
            (User.email == email) |
            (User.username == username)
        ).first()

        if existing_user:

            if existing_user.email == email:
                flash('Email already registered. Please login.', 'warning')

            elif existing_user.username == username:
                flash('Username already taken.', 'warning')

            return redirect(url_for('register'))

        hashed_password = generate_password_hash(password)

        new_user = User(
            username=username,
            email=email,
            password=hashed_password
        )

        db.session.add(new_user)
        db.session.commit()
 
        flash('Registration successful! You can now log in.', 'success')
 


        return redirect(url_for('login'))

    return render_template('register.html', form=form)

@app.route('/login', methods=['GET', 'POST'])
def login():

    # Check whether the user is already logged in
    if 'user_id' in session:
        flash('You are already logged in!', 'info')
        return redirect(url_for('dashboard'))

    form = LoginForm()

    if form.validate_on_submit():

        username = form.username.data.strip()
        password = form.password.data

        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password):

            session['user_id'] = user.id

            flash(
                f'Welcome, {user.username}! You have logged in successfully.',
                'success'
            )

            return redirect(url_for('dashboard'))

        else:
            flash(
                'Invalid username or password. Please try again.',
                'danger'
            )

    return render_template('login.html', form=form)


@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():

    login_check = check_user_logged_in()

    if login_check:
        return login_check

    # Check whether this user has already submitted an application
    existing_application = Application.query.filter_by(
        user_id=session['user_id']
    ).first()

    if existing_application:
        return render_template(
        'dashboard.html',
        form=None,
        application=existing_application
    )

    form = ApplicationForm()

    if form.validate_on_submit():

        new_application = Application(
            user_id=session['user_id'],
            Name=form.Name.data,
            Mobile_Number=form.Mobile_Number.data,
            Address=form.Address.data,
            Gender=form.Gender.data,
            Blood_Group=form.Blood_Group.data
        )

        db.session.add(new_application)
        db.session.commit()

        flash('Application submitted successfully!', 'success')

        return redirect(url_for('dashboard'))

    return render_template('dashboard.html', form=form)

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    flash('Successfully logged out!', 'success')
    return redirect(url_for('home'))

@app.route('/admin', methods=['GET', 'POST'])
def admin():
    form = RegisterForm()

    if form.validate_on_submit():
        username = form.username.data
        password = form.password.data

        admin = Admin.query.filter_by(username=username).first()

        if admin and check_password_hash(admin.password, password):
            session['admin_id'] = admin.id
            flash('Successfully logged in as admin!', 'success')
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Invalid username or password.', 'danger')

    return render_template('admin_login.html', form=form)



@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():

    if 'admin_id' in session:
        return redirect(url_for('admin_dashboard'))

    form = AdminLoginForm()

    if form.validate_on_submit():

        username = form.username.data.strip()
        password = form.password.data

        admin = Admin.query.filter_by(
            username=username
        ).first()

        if admin and check_password_hash(
            admin.password, password
        ):

            session['admin_id'] = admin.id

            flash(
                'Welcome, Pratik! Admin login successful.',
                'success'
            )

            return redirect(url_for('admin_dashboard'))

        else:
            flash(
                'Invalid administrator credentials.',
                'danger'
            )

    return render_template('admin_login.html', form=form)

@app.route('/admin/dashboard')
def admin_dashboard():

    if 'admin_id' not in session:
        flash('Please log in as administrator.', 'warning')
        return redirect(url_for('admin_login'))

    applications = (
        db.session.query(Application, User)
        .join(User, Application.user_id == User.id)
        .order_by(Application.id.desc())
        .all()
    )

    total = Application.query.count()

    accepted = Application.query.filter_by(
        status='Accepted'
    ).count()

    declined = Application.query.filter_by(
        status='Declined'
    ).count()

    pending = Application.query.filter_by(
        status='Pending'
    ).count()

    reviewed = accepted + declined

    acceptance_rate = (
        (accepted / reviewed) * 100 if reviewed else 0
    )

    return render_template(
        'admin_dashboard.html',
        applications=applications,
        total=total,
        accepted=accepted,
        declined=declined,
        pending=pending,
        acceptance_rate=round(acceptance_rate, 1)
    )

@app.route(
    '/admin/application/<int:application_id>/<action>',
    methods=['POST']
)
def review_application(application_id, action):

    if 'admin_id' not in session:
        flash('Administrator login required.', 'warning')
        return redirect(url_for('admin_login'))

    if action not in ['accept', 'decline']:
        flash('Invalid review action.', 'danger')
        return redirect(url_for('admin_dashboard'))

    application = db.session.get(Application, application_id)

    if application is None:
        flash('Application not found.', 'danger')
        return redirect(url_for('admin_dashboard'))

    if application.status != 'Pending':
        flash('This application has already been reviewed.', 'warning')
        return redirect(url_for('admin_dashboard'))

    if action == 'accept':
        application.status = 'Accepted'
    else:
        application.status = 'Declined'

    application.reviewed_at = db.func.now()
    application.reviewed_by = session['admin_id']

    db.session.commit()

    flash(
        f'Application #{application.id} has been {application.status.lower()}.',
        'success'
    )

    return redirect(url_for('admin_dashboard'))

@app.route('/admin/logout')
def admin_logout():

    session.pop('admin_id', None)

    flash('Administrator logged out successfully.', 'success')

    return redirect(url_for('admin_login'))

with app.app_context():

    db.create_all()

    # Create the default administrator if one doesn't exist
    existing_admin = Admin.query.filter_by(
        username='admin'
    ).first()

    if not existing_admin:

        admin_password = generate_password_hash('0000')

        new_admin = Admin(
            username='admin',
            password=admin_password
        )

        db.session.add(new_admin)
        db.session.commit()

        print("Administrator account created successfully!")

    else:
        print("Administrator account already exists.")

    print("Database tables:", db.metadata.tables.keys())


if __name__ == '__main__':
    app.run(debug=True)
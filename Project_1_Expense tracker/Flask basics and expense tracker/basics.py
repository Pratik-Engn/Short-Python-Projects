import email
from tabnanny import check

from flask import Flask, request, render_template, redirect, url_for, flash, session
from forms import ExpenseForm, RegistrationForm,LoginForm
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)
app.config['SECRET_KEY'] = "d29b6d4bf26ffc368bcde17a78c67e7cc85779907ed1722a6b7eafedf53dcf3c"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///expenses.db'

#user_expenses = [
 #   {'Id': 1, 'description': 'Groceries',        'amount': 850.99,  'category': 'Food', 'date': '2024-06-01'},
  #  {'Id': 2, 'description': 'Uber ride',        'amount': 220.00,  'category': 'Transport', 'date': '2024-06-02'},
   # {'Id': 3, 'description': 'Lunch',            'amount': 400.00,  'category': 'Food', 'date': '2024-06-03'},
  #  {'Id': 4, 'description': 'Electricity bill', 'amount': 1200.00, 'category': 'Bills', 'date': '2024-06-04'},
   # {'Id': 5, 'description': 'Ola ride',         'amount': 180.00,  'category': 'Transport', 'date': '2024-06-05'},
   #{'Id': 6, 'description': 'Netflix',          'amount': 499.00,  'category': 'Entertainment', 'date': '2024-06-06'},
#]
#users=[]
db = SQLAlchemy(app)
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), nullable=False, unique=True)
    email = db.Column(db.String(50), nullable=False, unique=True)
    password = db.Column(db.String(50), nullable=False)
    expenses = db.relationship('Expense', backref='user', lazy=True)
    def __str__(self):
        return f"User('{self.username}', '{self.email}')"
class Expense(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    description = db.Column(db.String(100), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    date = db.Column(db.DateTime, nullable=False)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey('user.id'),
        nullable=False
    )

    def __str__(self):
        return f"Expense('{self.description}', '{self.amount}', '{self.category}')"

def check_user_logged_in():
    return 'user_id' in session

@app.route('/')
def home():
    flash("Welcome to the Expense Tracker!", "Success")
    return render_template('home.html')



@app.route('/expenses')
def expenses():

    if not check_user_logged_in():
        flash('Please log in to access your expenses.', 'danger')
        return redirect(url_for('login'))

    # Get the logged-in user
    current_user = db.session.get(User, session['user_id'])

    if current_user is None:
        session.clear()
        return redirect(url_for('login'))

    # Retrieve all expenses belonging to this user
    user_expenses = Expense.query.filter_by(
        user_id=current_user.id
    ).order_by(Expense.date.desc()).all()

    return render_template(
        'expenses.html',
        expenses=user_expenses
    )


@app.route('/expense/<int:expense_id>')
def expense_detail(expense_id):

    # Step 1: Check login
    if not check_user_logged_in():
        flash('Please log in to continue.', 'danger')
        return redirect(url_for('login'))

    # Step 2: Retrieve the expense belonging to this user
    expense = Expense.query.filter_by(
        id=expense_id,
        user_id=session['user_id']
    ).first()

    # Step 3: If expense does not exist, show custom page
    if expense is None:
        return render_template(
            'expense_not_found.html',
            expense_id=expense_id
        ), 404

    # Step 4: If expense exists, show its details
    return render_template(
        'single_expense.html',
        expense=expense
    )


@app.route('/expenses/delete/<int:expense_id>', methods=['POST'])
def delete_expense(expense_id):

    if not check_user_logged_in():
        flash('Please log in to access your expenses.', 'danger')
        return redirect(url_for('login'))

    
    expense = Expense.query.filter_by(
        id=expense_id,
        user_id=session['user_id']
    ).first()

   
    if expense is None:
        flash('Expense not found.', 'danger')
        return redirect(url_for('expenses'))

    
    db.session.delete(expense)
    db.session.commit()

    flash('Expense deleted successfully!', 'success')

    return redirect(url_for('expenses'))


    
@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():

    if not check_user_logged_in():
        flash('Please log in to access the dashboard.', 'danger')
        return redirect(url_for('login'))

    # Get the currently logged-in user
    user = db.session.get(User, session['user_id'])

    if user is None:
        session.clear()
        return redirect(url_for('login'))

    # Fetch expenses belonging to this user
    user_expenses = user.expenses

    # Calculate total expenses
    total = 0
    for exp in user_expenses:
        total += exp.amount

    # Count transactions
    transaction_count = len(user_expenses)

    # Category-wise breakdown
    breakdown = {}

    for exp in user_expenses:
        if exp.category in breakdown:
            breakdown[exp.category] += exp.amount
        else:
            breakdown[exp.category] = exp.amount

    n_categories = len(breakdown)

    
    return render_template(
    'dashboard.html',
    total_spent=total,
    total_transactions=transaction_count,
    total_categories=n_categories,
    spend_by_category=breakdown
)





@app.route('/add', methods=['GET', 'POST'])
def add_expense():

    if not check_user_logged_in():
        flash('Please log in to add expenses.', 'danger')
        return redirect(url_for('login'))

    form = ExpenseForm()

    if form.validate_on_submit():

        amount = form.amount.data
        category = form.category.data
        date = form.date.data
        description = form.description.data

        # Get currently logged-in user
        current_user = db.session.get(User, session['user_id'])

        # Convert date into datetime
        expense_date = datetime.combine(date, datetime.min.time())

        # Create Expense object
        new_expense = Expense(
            amount=amount,
            category=category,
            date=expense_date,
            description=description,
            user_id=current_user.id
        )

        # Save expense to database
        db.session.add(new_expense)
        db.session.commit()

        flash('Expense added successfully!', 'success')
        return redirect(url_for('expenses'))

    return render_template('add_expense.html', form=form)


        

@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()

    if form.validate_on_submit():

        username = form.username.data
        email = form.email.data
        password = form.password.data

        # Check whether the user already exists
        existing_user = User.query.filter((User.email == email) | (User.username == username)).first()

        if existing_user:
            flash('Username or email already exists.', 'danger')
            return render_template('register.html', form=form)

       
        new_user = User(username=username,email=email,password=generate_password_hash(password))
        db.session.add(new_user)
        db.session.commit()

        flash(f'Account created for {username}!', 'success')
        return redirect(url_for('login'))

    return render_template('register.html', form=form)


@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        email = form.email.data
        password = form.password.data
        existing_user = User.query.filter((User.email == email)).first()
    
        if existing_user and check_password_hash(existing_user.password, password):
            session['user_id'] = existing_user.id
            session['username'] = existing_user.username
            flash(f"Welcome back, {existing_user.username}!", 'success')
            return redirect(url_for('dashboard'))
        
        flash('Invalid email or password.', 'danger')
       
    return render_template('login.html', form=form)


@app.route('/logout', methods=['GET', 'POST'])
def logout():
    session.clear()
    flash('You have been logged out.', 'success')
    return redirect(url_for('home'))


# ==========================================
# COMMON ERROR HANDLERS
# ==========================================

@app.errorhandler(404)
def page_not_found(error):
    return render_template(
        'error.html',
        error_title='Page Not Found',
        error_message="Sorry! We couldn't find the page you're looking for.",
        error_detail="The page may have been moved, deleted, or the URL may be incorrect.",
        error_code=404
    ), 404


@app.errorhandler(403)
def forbidden(error):
    return render_template(
        'error.html',
        error_title='Access Forbidden',
        error_message="You don't have permission to access this resource.",
        error_detail="Please check your account permissions and try again.",
        error_code=403
    ), 403


@app.errorhandler(500)
def internal_server_error(error):
    db.session.rollback()

    return render_template(
        'error.html',
        error_title='Something Went Wrong',
        error_message="An unexpected error occurred.",
        error_detail="Please try again later.",
        error_code=500
    ), 500


if __name__ == "__main__":
    app.run(debug=True)
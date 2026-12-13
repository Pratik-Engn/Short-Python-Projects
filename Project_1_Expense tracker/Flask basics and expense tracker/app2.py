from flask import Flask, flash, url_for
app=flash(__name__)
app.route('/')
def home():
    return "<h1>Welcome to expense tracker</h1>"

with app.test_request_context():
    print(url_for('home'))
app.route('/expenses/<int:expense_id>',methods=['GET','POST'])
def expense_details(expense_id):
    return f"<h1>Expense details for expense id: {expense_id}</h1>"

with app.test_request_context():
    generate_url=url_for('expense_details',expense_id=5)
    print(generate_url)
if __name__=="__main__":
    app.run(debug=True)
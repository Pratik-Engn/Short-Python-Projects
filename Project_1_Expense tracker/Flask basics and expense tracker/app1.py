from flask import Flask, jsonify

app=Flask(__name__)

@app.route('/ping')
def ping():
    return "pinging....."

@app.route('/api/summary')
def summary():
    return jsonify({'total_expenses': 1000, 'currency': 'INR'})

@app.route('/notfound')
def notfound():
    return "Page not found", 404
@app.route('/expenses/<int:expense_id>')
def get_expense(expense_id):
    return jsonify({'id': expense_id, 'amount': 100, 'currency': 'INR'})

@app.route('/expenses/category/<string:category_name>')
def get_expenses_by_category(category_name):
    return jsonify({'category': category_name, 'expenses': []})

if __name__ == '__main__':
    app.run(debug=True)
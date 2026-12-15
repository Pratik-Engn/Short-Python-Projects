from flask import Flask,jsonify
app = Flask(__name__)

@app.route('/api/summary')
def summary():
    return jsonify({'total_forms_received': 1000, })

@app.route('/notfound')
def notfound():
    return "Page not found", 404

if __name__ == '__main__':
    app.run(debug=True)
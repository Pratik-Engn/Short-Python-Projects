from flask import Flask, flash, render_template,url_for
app = Flask(__name__)   
@app.route('/')
def homepage():
    return render_template('homepage.html')
@app.route('/about')
def about():
    return render_template('about.html')
@app.route('/results/<int:results_id>')
def results_details(results_id):
    return render_template('results_details.html', results_id=results_id)

@app.route('/users/<int:user_id>')
def user_profile(user_id):
    return render_template('user_profile.html', user_id=user_id)

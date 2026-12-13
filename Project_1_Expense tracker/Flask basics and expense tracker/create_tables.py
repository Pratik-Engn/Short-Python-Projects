"""this code is used to create the tables in the database"""


from basics import app,db

with app.app_context():
    db.create_all()
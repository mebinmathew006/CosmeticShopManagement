from flask import *
from public import public
from admin import admin
from staff import staff
from user import user


app=Flask(__name__)
app.secret_key="asdfg"
app.register_blueprint(public)
app.register_blueprint(admin,url_prefix='/admin')
app.register_blueprint(staff,url_prefix='/staff')
app.register_blueprint(user,url_prefix='/user')

app.run(debug=True,port=5012)
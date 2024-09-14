from flask import *
from database import *

public=Blueprint('public',__name__)


@public.route('/')
def main_home():
	return render_template('main_home.html')


@public.route('/login',methods=['get','post'])
def login():
	if 'submit' in request.form:
		uname=request.form['uname']
		pwd=request.form['pwd']
		q="SELECT * FROM `login` WHERE(`username`='%s' AND `password`='%s')"%(uname,pwd)
		res=select(q)
		print(res)
		if res:
			session['username']=res[0]['username']
			if res[0]['usertype']=='admin':
				
				return redirect(url_for('admin.admin_home'))
			if res[0]['usertype']=='staff':
				
				q="SELECT * FROM `staff` WHERE `username`='%s'"%(session['username'])
				res=select(q)
				if res:
					session['staff_id']=res[0]['staff_id']
					return redirect(url_for('staff.staff_home'))

			if res[0]['usertype']=='user':
				
				q="SELECT * FROM `users` WHERE `username`='%s'"%(session['username'])
				res=select(q)
				if res:
        
					session['user_id']=res[0]['user_id']
					return redirect(url_for('user.user_home'))
				
				else:
					flash('Access Denied...')
	return render_template('login.html')


@public.route('/user_register',methods=['get','post'])
def user_register():
	if 'submit' in request.form:
		fname=request.form['fname']
		lname=request.form['lname']
		hname=request.form['hname']
		place=request.form['place']
		pin=request.form['pin']
		phone=request.form['phone']
		email=request.form['email']
		pwd=request.form['pwd']

		q="INSERT INTO `login`(`username`,`password`,`usertype`) VALUES('%s','%s','user')"%(email,pwd)
		insert(q)
		q="INSERT INTO `users`(`username`,`first_name`,`last_name`,`house_name`,`place`,pincode,`phone`,`email`) VALUES('%s','%s','%s','%s','%s','%s','%s','%s')"%(email,fname,lname,hname,place,pin,phone,email)

		insert(q)
		flash('success...')
		return redirect(url_for('public.login'))

	return render_template('user_register.html')
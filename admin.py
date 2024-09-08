from flask import *
from database import *
import uuid

admin=Blueprint('admin',__name__)


@admin.route('/admin_home')
def admin_home():
	return render_template('admin_home.html')

@admin.route('/admin_manage_staff',methods=['get','post'])
def admin_manage_staff():
	data={}
	q="SELECT  * FROM `staff`"
	data['staff']=select(q)


	if 'action' in request.args:
		action=request.args['action']
		sid=request.args['sid']
	else:
		action=None

	if action=='update':
		q="select * from staff where staff_id='%s'"%(sid)
		data['updatess']=select(q)

	if action=='delete':
		q="delete from staff where staff_id='%s'"%(sid)
		delete(q)
		flash('removed...')
		return redirect(url_for('admin.admin_manage_staff'))

	if 'submits' in request.form:
		fname=request.form['fname']
		lname=request.form['lname']
		hname=request.form['hname']
		place=request.form['place']
		phone=request.form['phone']
		email=request.form['email']
		pwd=request.form['pwd']

		# q="update `login` set `username'=%s' where "%(email,pwd)
		# insert(q)
		q="update `staff` set `username`='%s',`first_name`='%s',`last_name`='%s',`house_name`='%s',`place`='%s',`phone`='%s',`email`='%s' where staff_id='%s'"%(email,fname,lname,hname,place,phone,email,sid)
		update(q)
		flash('successfully updated')
		return redirect(url_for('admin.admin_manage_staff'))

	if 'submit' in request.form:
		fname=request.form['fname']
		lname=request.form['lname']
		hname=request.form['hname']
		place=request.form['place']
		phone=request.form['phone']
		email=request.form['email']
		pwd=request.form['pwd']

		q="INSERT INTO `login`(`username`,`password`,`usertype`) VALUES('%s','%s','staff')"%(email,pwd)
		insert(q)
		q="INSERT INTO `staff`(`username`,`first_name`,`last_name`,`house_name`,`place`,`phone`,`email`) VALUES('%s','%s','%s','%s','%s','%s','%s')"%(email,fname,lname,hname,place,phone,email)

		insert(q)
		flash('success...')
		return redirect(url_for('admin.admin_manage_staff'))
	return render_template('admin_manage_staff.html',data=data)


@admin.route('/admin_manage_category',methods=['get','post'])
def admin_manage_category():
	data={}
	q="select * from category"
	data['cat']=select(q)
	if 'action' in request.args:
		action=request.args['action']
		cid=request.args['cid']
	else:
		action=None
	if action=='update':
		q="select * from category where cat_id='%s'"%(cid)
		data['updatess']=select(q)
	if action=='delete':
		q="delete from category where cat_id='%s'"%(cid)
		delete(q)
		flash('removed...')
		return redirect(url_for('admin.admin_manage_category'))
	if 'submits' in request.form:
		cname=request.form['cname']
		desc=request.form['desc']
		q="update`category` set `cat_name`='%s',`description`='%s' where cat_id='%s'"%(cname,desc,cid)
		update(q)
		flash('successfully updated...')
		return redirect(url_for('admin.admin_manage_category'))

	if 'submit' in request.form:
		cname=request.form['cname']
		desc=request.form['desc']
		q="INSERT INTO `category`(`cat_name`,`description`) VALUE('%s','%s')"%(cname,desc)
		insert(q)
		flash('success...')
		return redirect(url_for('admin.admin_manage_category'))

	return render_template('admin_manage_category.html',data=data)


@admin.route('/admin_manage_sub_category',methods=['get','post'])
def admin_manage_sub_category():
	data={}
	q="SELECT * FROM `subcategory` INNER JOIN `category` USING(`cat_id`)"
	data['subcat']=select(q)

	q="select * from category"
	data['cat']=select(q)

	if 'action' in request.args:
		action=request.args['action']
		sid=request.args['sid']
	else:
		action=None
	if action=='update':
		q="select * from subcategory where subcat_id='%s'"%(sid)
		data['updatess']=select(q)
	if action=='delete':
		q="delete from subcategory where subcat_id='%s'"%(sid)
		delete(q)
		flash('removed...')
		return redirect(url_for('admin.admin_manage_sub_category'))
	if 'submits' in request.form:
		cname=request.form['cname']
		sname=request.form['sname']
		desc=request.form['desc']
		q="update`subcategory` set `cat_id`='%s',subcat_name='%s',`description`='%s' where subcat_id='%s'"%(cname,sname,desc,sid)
		update(q)
		flash('successfully updated...')
		return redirect(url_for('admin.admin_manage_sub_category'))

	if 'submit' in request.form:
		cname=request.form['cname']
		sname=request.form['sname']
		desc=request.form['desc']
		q="INSERT INTO `subcategory`(cat_id,`subcat_name`,`description`) VALUES('%s','%s','%s')"%(cname,sname,desc)
		insert(q)
		flash('success...')
		return redirect(url_for('admin.admin_manage_sub_category'))

	return render_template('admin_manage_sub_category.html',data=data)

@admin.route('/admin_manage_brand',methods=['get','post'])
def admin_manage_brand():
	data={}
	q="SELECT * FROM `brand`"
	data['brand']=select(q)

	if 'action' in request.args:
		action=request.args['action']
		bid=request.args['bid']
	else:
		action=None
	if action=='update':
		q="select * from brand where brand_id='%s'"%(bid)
		data['updatess']=select(q)
	if action=='delete':
		q="delete from brand where brand_id='%s'"%(bid)
		delete(q)
		flash('removed...')
		return redirect(url_for('admin.admin_manage_brand'))
	if 'submits' in request.form:
		bname=request.form['bname']
		desc=request.form['desc']
		q="update`brand` set `brand_name`='%s',`description`='%s' where brand_id='%s'"%(bname,desc,bid)
		update(q)
		flash('successfully updated...')
		return redirect(url_for('admin.admin_manage_brand'))

	if 'submit' in request.form:
		bname=request.form['bname']
		desc=request.form['desc']
		q="INSERT INTO `brand`(`brand_name`,`description`) VALUE('%s','%s')"%(bname,desc)
		insert(q)
		flash('success...')
		return redirect(url_for('admin.admin_manage_brand'))


	return render_template('admin_manage_brand.html',data=data)

@admin.route('/admin_manage_item',methods=['get','post'])
def admin_manage_item():
	data={}
	q="SELECT * FROM `item` INNER JOIN `subcategory` USING(`subcat_id`) INNER JOIN `brand` USING(`brand_id`)"
	data['item']=select(q)

	q="SELECT * FROM `subcategory`"
	data['subcat']=select(q)

	q="SELECT * FROM `brand`"
	data['brand']=select(q)

	if 'action' in request.args:
		action=request.args['action']
		item_id=request.args['item_id']
	else:
		action=None
	if action=='update':
		q="SELECT * FROM `item` INNER JOIN `subcategory` USING(`subcat_id`) INNER JOIN `brand` USING(`brand_id`) where item_id='%s'"%(item_id)

		data['updatess']=select(q)
	if action=='delete':
		q="delete from item where item_id='%s'"%(item_id)
		delete(q)
		flash('removed...')
		return redirect(url_for('admin.admin_manage_item'))


	if 'submits' in request.form:
		sname=request.form['sname']
		bname=request.form['bname']
		item=request.form['item']
		qty=request.form['qty']
		mrp=request.form['mrp']
		image=request.files['image']
		path="static/uploads/"+str(uuid.uuid4())+image.filename
		image.save(path)

		desc=request.form['desc']
		# stock=request.form['stock']
		q="update `item` set `subcat_id`='%s',`brand_id`='%s',`name`='%s',`quantity`='%s',`mrp`='%s',`image`='%s',`description`='%s' where item_id='%s'"%(sname,bname,item,qty,mrp,path,desc,item_id)
		update(q)
		
		flash('successfully updated...')
		return redirect(url_for('admin.admin_manage_item'))

	if 'submit' in request.form:
		sname=request.form['sname']
		bname=request.form['bname']
		item=request.form['item']
		qty=request.form['qty']
		mrp=request.form['mrp']
		image=request.files['image']
		path="static/uploads/"+str(uuid.uuid4())+image.filename
		image.save(path)
		desc=request.form['desc']
		# stock=request.form['stock']
		q="INSERT INTO `item`(`subcat_id`,`brand_id`,`name`,`quantity`,`mrp`,`image`,`description`,`stocks`) VALUES('%s','%s','%s','%s','%s','%s','%s','0')"%(sname,bname,item,qty,mrp,path,desc)
		insert(q)
		flash('success...')
		return redirect(url_for('admin.admin_manage_item'))
	return render_template('admin_manage_item.html',data=data)


@admin.route('/admin_make_purchase',methods=['get','post'])
def admin_make_purchase():
	data={}
	mrp=request.args['mrp']
	data['mrp']=mrp
	stocks=request.args['stocks']

	item_id=request.args['item_id']
	q="SELECT *,CONCAT(`first_name`,' ',`last_name`) AS st_name FROM `staff`"
	st=select(q)
	data['staff']=st
 
	q="SELECT * FROM `vendors`"
	vendor=select(q)
	data['vendor']=vendor
 
	if 'purchase' in request.form:
		# staff=request.form['staff']
		vendors=request.form['vendor']
		pqnty=request.form['pqnty']
		ptotal=request.form['ptotal']
		bnum=request.form['bnum']
		mfd=request.form['mfd']
		expd=request.form['expd']
		# stocks_hand=int(stocks)+int(pqnty)
		# print(stocks_hand)

		q="INSERT INTO `purchase_master` VALUES(NULL,'0','%s','%s',CURDATE())"%(vendors,ptotal)
		mp_id=insert(q)
		q="INSERT INTO `purchase_child` VALUES(NULL,'%s','%s','%s','%s','%s','%s','%s','%s','%s')"%(mp_id,vendors,item_id,pqnty,ptotal,pqnty,expd,bnum,mfd)
		insert(q)
		q="UPDATE `item` SET `stocks`=`stocks`+'%s' WHERE `item_id`='%s'"%(pqnty,item_id)
		update(q)

		return redirect(url_for("admin.admin_manage_item"))
 
	return render_template('admin_make_purchase.html',data=data)


@admin.route('/admin_manage_vendors',methods=['get','post'])
def admin_manage_vendors():
	data={}
	q="SELECT * FROM `vendors`"
	data['vendor']=select(q)

	if 'action' in request.args:
		action=request.args['action']
		vid=request.args['vid']
	else:
		action=None
	if action=='update':
		q="select * from vendors where vendor_id='%s'"%(vid)
		data['updatess']=select(q)
	if action=='delete':
		q="delete from vendors where vendor_id='%s'"%(vid)
		delete(q)
		flash('removed...')
		return redirect(url_for('admin.admin_manage_vendors'))


	if 'submits' in request.form:
		cname=request.form['cname']
		details=request.form['details']
		est=request.form['est']
		q="UPDATE `vendors` set `company_name`='%s',`details`='%s',`est_year`='%s' where vendor_id='%s'"%(cname,details,est,vid)
		update(q)
		flash('successfully updated...')
		return redirect(url_for('admin.admin_manage_vendors'))

	if 'submit' in request.form:
		cname=request.form['cname']
		details=request.form['details']
		est=request.form['est']
		q="INSERT INTO `vendors`(`company_name`,`details`,`est_year`)VALUES('%s','%s','%s')"%(cname,details,est)
		insert(q)
		flash('success...')
		return redirect(url_for('admin.admin_manage_vendors'))
	return render_template('admin_manage_vendors.html',data=data)

@admin.route('/admin_view_customers')
def admin_view_customers():
	data={}
	q="SELECT *,CONCAT(`first_name`,' ',`last_name`) AS `name` FROM `users`"
	data['user']=select(q)
	return render_template('admin_view_customers.html',data=data)


@admin.route('/admin_view_complaints_and_send_reply')
def admin_view_complaints_and_send_reply():
	data={}
	q="SELECT *,CONCAT(`first_name`,' ',`last_name`) AS `name` FROM `complaints` INNER JOIN `users` USING(`user_id`)"
	res=select(q)
	data['complaints']=res

	j=0
	for i in range(1,len(res)+1):
		print('submit'+str(i))
		if 'submit'+str(i) in request.form:
			reply=request.form['reply'+str(i)]
			print(reply)
			print(j)
			print(res[j]['complaint_id'])
			q="update complaints set reply='%s' where complaint_id='%s'" %(reply,res[j]['complaint_id'])
			print(q)
			update(q)
			flash("success")
			return redirect(url_for('admin.admin_view_complaints_and_send_reply')) 	
		j=j+1
	return render_template('admin_view_complaints_and_send_reply.html',data=data)




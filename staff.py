from flask import *
from database import *
import uuid

staff=Blueprint('staff',__name__)


@staff.route('/staff_home')
def staff_home():
	return render_template('staff_home.html')



@staff.route('/staff_manage_category',methods=['get','post'])
def staff_manage_category():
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
		return redirect(url_for('staff.staff_manage_category'))
	if 'submits' in request.form:
		cname=request.form['cname']
		desc=request.form['desc']
		q="update`category` set `cat_name`='%s',`description`='%s' where cat_id='%s'"%(cname,desc,cid)
		update(q)
		flash('successfully updated...')
		return redirect(url_for('staff.staff_manage_category'))

	if 'submit' in request.form:
		cname=request.form['cname']
		desc=request.form['desc']
		q="INSERT INTO `category`(`cat_name`,`description`) VALUE('%s','%s')"%(cname,desc)
		insert(q)
		flash('success...')
		return redirect(url_for('staff.staff_manage_category'))

	return render_template('staff_manage_category.html',data=data)


@staff.route('/staff_manage_sub_category',methods=['get','post'])
def staff_manage_sub_category():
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
		return redirect(url_for('staff.staff_manage_sub_category'))
	if 'submits' in request.form:
		cname=request.form['cname']
		sname=request.form['sname']
		desc=request.form['desc']
		q="update`subcategory` set `cat_id`='%s',subcat_name='%s',`description`='%s' where subcat_id='%s'"%(cname,sname,desc,sid)
		update(q)
		flash('successfully updated...')
		return redirect(url_for('staff.staff_manage_sub_category'))

	if 'submit' in request.form:
		cname=request.form['cname']
		sname=request.form['sname']
		desc=request.form['desc']
		q="INSERT INTO `subcategory`(cat_id,`subcat_name`,`description`) VALUES('%s','%s','%s')"%(cname,sname,desc)
		insert(q)
		flash('success...')
		return redirect(url_for('staff.staff_manage_sub_category'))

	return render_template('staff_manage_sub_category.html',data=data)

@staff.route('/staff_manage_brand',methods=['get','post'])
def staff_manage_brand():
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
		return redirect(url_for('staff.staff_manage_brand'))
	if 'submits' in request.form:
		bname=request.form['bname']
		desc=request.form['desc']
		q="update`brand` set `brand_name`='%s',`description`='%s' where brand_id='%s'"%(bname,desc,bid)
		update(q)
		flash('successfully updated...')
		return redirect(url_for('staff.staff_manage_brand'))

	if 'submit' in request.form:
		bname=request.form['bname']
		desc=request.form['desc']
		q="INSERT INTO `brand`(`brand_name`,`description`) VALUE('%s','%s')"%(bname,desc)
		insert(q)
		flash('success...')
		return redirect(url_for('staff.staff_manage_brand'))


	return render_template('staff_manage_brand.html',data=data)

@staff.route('/staff_manage_item',methods=['get','post'])
def staff_manage_item():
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
		return redirect(url_for('staff.staff_manage_item'))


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
		return redirect(url_for('staff.staff_manage_item'))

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
		return redirect(url_for('staff.staff_manage_item'))
	return render_template('staff_manage_item.html',data=data)


@staff.route('/staff_make_purchase',methods=['get','post'])
def staff_make_purchase():
	data={}
	mrp=request.args['mrp']
	data['mrp']=mrp
	stocks=request.args['stocks']
	staff_id=session['staff_id']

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

		q="INSERT INTO `purchase_master` VALUES(NULL,'%s','%s','%s',CURDATE())"%(staff_id,vendors,ptotal)
		mp_id=insert(q)
		q="INSERT INTO `purchase_child` VALUES(NULL,'%s','%s','%s','%s','%s','%s','%s','%s','%s')"%(mp_id,vendors,item_id,pqnty,ptotal,pqnty,expd,bnum,mfd)
		insert(q)
		q="UPDATE `item` SET `stocks`=`stocks`+'%s' WHERE `item_id`='%s'"%(pqnty,item_id)
		update(q)

		return redirect(url_for("staff.staff_manage_item"))
 
	return render_template('staff_make_purchase.html',data=data)



@staff.route('/staff_view_payment',methods=['get','post'])
def staff_view_payment():
	data={}
	q="SELECT *,CONCAT(`first_name`,' ',`last_name`) AS `name` FROM `payment` INNER JOIN `order_master` USING(`order_master_id`) INNER JOIN users USING(`user_id`)"
	data['payment']=select(q)
	return render_template('staff_view_payment.html',data=data)


@staff.route('/staff_view_online_orders')
def staff_view_online_orders():
	data={}
	q="SELECT *,order_details.`quantity` AS o_qty FROM `order_master` INNER JOIN `order_details` USING(`order_master_id`) INNER JOIN item USING(item_id)"
	data['order']=select(q)
	return render_template('staff_view_online_orders.html',data=data)


@staff.route('/staff_view_user_details')
def staff_view_user_details():
	data={}
	uid=request.args['uid']
	q="SELECT * FROM `users` WHERE `user_id`='%s'"%(uid)
	data['user']=select(q)
	return render_template('staff_view_user_details.html',data=data)







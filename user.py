from flask import *
from database import *
import uuid

user=Blueprint('user',__name__)


@user.route('/user_home')
def user_home():
	return render_template('user_home.html')

@user.route('/user_send_complaint',methods=['get','post'])
def user_send_complaint():
	data={}
	uid=session['user_id']

	if 'submit' in request.form:
		
		complaint=request.form['Complaint']
		q="INSERT INTO `complaints`(`user_id`,`complaint`,`reply`,`date_time`)VALUES('%s','%s','pending',NOW())"%(uid,complaint)
		insert(q)

		flash("success...")

		return redirect(url_for('user.user_send_complaint'))

	q="SELECT * FROM `complaints` WHERE `user_id`='%s'"%(uid)
	res=select(q)
	data['complaints']=res
	return render_template('user_send_complaint.html',data=data)


@user.route('/user_view_products',methods=['get','post'])
def user_view_products():

	data={}
	if 'ser' in request.form:
		se='%'+request.form['se']+'%'
		q="SELECT * FROM item INNER JOIN brand USING(brand_id) INNER JOIN `subcategory` USING(`subcat_id`) WHERE NAME LIKE '%s' ORDER BY quantity DESC "%(se)
		# q="SELECT *,products.price as sprice FROM products inner join brand using(brand_id) inner join purchase_child on item_id=products.product_id WHERE product_name LIKE '%s' ORDER BY quantity DESC"%(se)
	else:
		q="SELECT * FROM item inner join brand using(brand_id) INNER JOIN `subcategory` USING(`subcat_id`) ORDER BY quantity DESC"
		# q="SELECT *,products.price as sprice FROM products inner join brand using(brand_id) inner join purchase_child on item_id=products.product_id ORDER BY quantity DESC"
	data['item']=select(q)
	print(q)
	return render_template("user_view_products.html",data=data)
	

@user.route('/user_order_products',methods=['get','post'])
def user_order_products():
	data={}
	uid=session['user_id']
	item_id=request.args['item_id']
	q="SELECT * FROM `item` WHERE item_id='%s'"%(item_id)
	data['item']=select(q)

	if 'submit' in request.form:
		qty=request.form['qty']
		amount=request.form['amount']
		total=request.form['total']

		q="SELECT * FROM `order_master` WHERE `user_id`='%s' AND `status`='pending' "%(uid)
		res=select(q)
		if not res:
			
			q="UPDATE `order_master` SET `total`=`total`+'%s' WHERE `user_id`='%s' AND `status`='pending'"%(total,uid)
			update(q)	
			q="UPDATE `order_details` SET `quantity`=`quantity`+'%s',`amount`=`amount`+'%s' WHERE `item_id`='%s'"%(qty,total,item_id)
			update(q)
		else:
			
			q="INSERT INTO `order_master`(`user_id`,`date_time`,`total`,`status`) VALUES('%s',NOW(),'%s','pending')"%(uid,total)
			om_id=insert(q)
			q="INSERT INTO `order_details`(`order_master_id`,`item_id`,`quantity`,`amount`) VALUES('%s','%s','%s','%s')"%(om_id,item_id,qty,total)
			insert(q)
			flash('success...')

		
		return redirect(url_for('user.user_order_details',item_id=item_id))


	
	return render_template('user_order_products.html',data=data)


@user.route('user_order_details')
def user_order_details():
	item_id=request.args['item_id']
	data={}
	q="SELECT *,item.`name` AS item_name FROM `order_master` INNER JOIN `order_details` USING(`order_master_id`) INNER JOIN `item` USING(`item_id`) WHERE `order_master_id`='%s'"
	data['order']=select(q)
	return render_template('user_order_details.html',data=data)


@user.route('/user_view_accepted_orders')
def user_view_accepted_orders():
	data={}
	q="SELECT *,`order_details`.`quantity` AS o_qty FROM `order_master` INNER JOIN `order_details` USING(`order_master_id`) INNER JOIN `item` USING(item_id) WHERE `status`='pending' AND `user_id`='%s'"%(session['user_id'])
	data['view_order']=select(q)
	return render_template('user_view_accepted_orders.html',data=data)


@user.route('/user_make_payment',methods=['get','post'])
def user_make_payment():
	data={}
	om_id=request.args['om_id']
	amount=request.args['amount']
	data['amount']=amount
	if 'pay' in request.form:
		q="INSERT INTO `payment`(`order_master_id`,`amount`,`date`) VALUES('%s','%s',curdate())"%(om_id,amount)
		insert(q)
		flash('success...')
		return redirect(url_for('user.user_view_accepted_orders',om_id=om_id,amount=amount))

	return render_template('user_make_payment.html',data=data)


@user.route('/user_view_order_history')
def user_view_order_history():
	data={}
	q="select *,order_details.`amount` as a,order_details.`quantity` as oq from order_master inner join payment using(order_master_id) inner join order_details using(order_master_id) inner join item using(item_id) where order_master.user_id='%s'"%(session['user_id'])
	data['history']=select(q)
	return render_template("user_view_order_history.html",data=data)
	
	

	













import email
import os
from fileinput import filename

from flask import Flask, render_template, request, redirect,url_for,session
from flask_mysqldb import MySQL
from random import randint

app = Flask(__name__)
app.secret_key="mysecretkey"

UPLOAD_FOLDER = 'static/uploads/'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# MySQL Configuration
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'cloth_system'

mysql = MySQL(app)

# ------------------ ADD CATEGORY ------------------
@app.route('/add_category', methods=['GET', 'POST'])
def add_category():
    if request.method == 'POST':
        cat_name = request.form['category_name']
        cat_desc = request.form['category_description']
        cat_img = request.files['category_image']
        filename=cat_img.filename
        print(filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'],filename)
        print(file_path)
        cat_img.save(file_path)

        cur= mysql.connection.cursor()
        cur.execute("INSERT INTO addcategory (Name,image,description) VALUES (%s, %s, %s)",(cat_name, filename, cat_desc))
        mysql.connection.commit()
        cur.close()

        return "<script>alert('Record Inserted');</script>" + render_template('add_category.html')

    return render_template('add_category.html')


# ------------------ CATEGORY LIST ------------------
@app.route('/category_list',methods=['GET', 'POST'])
def category_list():
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM addcategory")
    data = cursor.fetchall()
    cursor.close()

    return render_template('category_list.html', value=data)


# ------------------ DELETE CATEGORY ------------------
@app.route('/delete_category', methods=['POST'])
def delete_category():
    if request.method == 'POST':
      details= request.form
    cat_id = request.form['cid']
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM addcategory WHERE ID=%s", (cat_id,))
    mysql.connection.commit()
    cur.close()

    return redirect('/category_list')


# ------------------ UPDATE CATEGORY ------------------
@app.route('/update_category', methods=['POST'])
def update_category():
    if request.method == 'POST':
     details= request.form
    cat_id = request.form['cid']
    cat_name = request.form['cat_name']
    cat_desc = request.form['cat_description']
    cat_img = request.form['cat_image']

    cur = mysql.connection.cursor()
    cur.execute("UPDATE addcategory set Name=%s, description=%s, image=%s WHERE ID=%s",
                (cat_name, cat_desc, cat_img,cat_id)
    )
    mysql.connection.commit()
    cur.close()

    return redirect('/category_list')


# ------------------ ADD PRODUCT ------------------
@app.route('/add_product', methods=['GET', 'POST'])
def add_product():
    if request.method == 'POST':
        details= request.form
        pdt_name = request.form['product_name']
        pdt_price = request.form['product_price']
        pdt_size = request.form['product_size']
        pdt_brand = request.form['product_brand']
        pdt_img = request.files['product_image']
        filename=pdt_img.filename
        file_path = os.path.join(app.config['UPLOAD_FOLDER'],filename)
        pdt_img.save(file_path)
        pdt_category = request.form['product_category']
        pdt_des = request.form['product_discount']
        pdt_color = request.form['product_color']

        cur= mysql.connection.cursor()
        cur.execute("INSERT INTO addproduct (Product_name,price,size,brand,image,category,discount_price,color) VALUES (%s, %s, %s,%s,%s,%s,%s,%s)",
                    (pdt_name,pdt_price,pdt_size,pdt_brand,filename,pdt_category,pdt_des,pdt_color))
        mysql.connection.commit()
        cur.close()

        return "<script>alert('Record Inserted');</script>" + render_template('add_product.html')

    return render_template('add_product.html')



# ------------------ USER LOGIN ------------------
@app.route('/user_login', methods=['GET', 'POST'])
def user_login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']


    return render_template('user_login.html')


# ------------------ USER REGISTER ------------------
@app.route('/user_register', methods=['GET', 'POST'])
def user_register():

    if request.method == 'POST':

        email = request.form['email']
        contact = request.form['contact']
        password = request.form['pass']

        cur = mysql.connection.cursor()

        cur.execute(
            "INSERT INTO tbl_userregister(email, contact, password) VALUES(%s,%s,%s)",
            (email, contact, password)
        )

        mysql.connection.commit()
        cur.close()

    return render_template('user_register.html')

# ------------------ PRODUCT LIST ------------------
@app.route('/product_list',methods=['GET', 'POST'])
def product_list():
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT * FROM addproduct")
    data1 = cursor.fetchall()
    cursor.close()

    return render_template('product_list.html', value=data1)

# ------------------ UPDATE PRODUCT ------------------

@app.route('/update_product', methods=['POST'])
def update_product():
    if request.method == 'POST':
        details= request.form
        prd_id = request.form['pid']
        pdt_name = request.form['product_name']
        pdt_price = request.form['pd_price']
        pdt_size = request.form['pd_size']
        pdt_brand = request.form['pd_brand']
        pdt_img = request.form['pd_image']
        pdt_category = request.form['pd_category']
        pdt_des = request.form['pd_dis_price']
        pdt_color = request.form['pd_color']


    cur = mysql.connection.cursor()
    cur.execute("UPDATE addproduct SET Product_Name=%s, price=%s, size=%s, brand=%s,image=%s, category=%s, discount_price=%s, color=%s WHERE ID=%s",
    (pdt_name, pdt_price, pdt_size, pdt_brand,pdt_img, pdt_category, pdt_des, pdt_color,prd_id))

    mysql.connection.commit()
    cur.close()
    return redirect('/product_list')

# ------------------ DELETE CATEGORY ------------------
@app.route('/delete_product', methods=['POST'])
def delete_product():
    if request.method == 'POST':
      details= request.form
    prd_id = request.form['pid']
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM addproduct WHERE ID=%s", (prd_id,))
    mysql.connection.commit()
    cur.close()

    return redirect('/product_list')

#-----------------------ADMIN LOGIN----------------------
@app.route('/admin_login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        details= request.form
        email = request.form['username']
        password = request.form['password']
        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM tbl_adminregister WHERE email=%s and password=%s", (email,password))
        data=cur.fetchone()
        if data:
            return redirect('/add_category')
        else:
            return "<script>alert('Login Failed')</script>"+render_template('admin_login.html')


    return render_template('admin_login.html')



# ------------------ ADMIN REGISTER ------------------
@app.route('/admin_register', methods=['GET', 'POST'])
def admin_register():
    if request.method == 'POST':
        nm = request.form['name']
        addr = request.form['add']
        email = request.form['email']
        cn = request.form['contact']
        passwd = request.form['pass']

        cur = mysql.connection.cursor()
        cur.execute(
            "INSERT INTO tbl_adminregister (Name,address,email,contact_no,password) VALUES (%s, %s, %s,%s,%s)",
            (nm,addr,email,cn,passwd))
        mysql.connection.commit()
        cur.close()

        return "<script>alert('Record Inserted');</script>" + render_template('admin_register.html')



    return render_template('admin_register.html')


#---------------------HOME index-----------------------
@app.route('/index',methods=['GET', 'POST'])
def index():
    return render_template('index')

#---------------------VIEW CATEGORY---------------------
@app.route('/view_category')
def view_category():

    cur = mysql.connection.cursor()

    cur.execute("SELECT * FROM addcategory")

    data = cur.fetchall()

    cur.close()

    return render_template('view_category.html', value=data)

#-----------------------PRODUCT CATEGORY----------------
@app.route('/products/<category>')
def products(category):

    print("Category:", category)

    cur = mysql.connection.cursor()

    cur.execute(
        "SELECT * FROM addproduct WHERE category=%s",
        (category,)
    )

    products = cur.fetchall()

    print("Products:", products)

    return render_template(
        'view_products.html',
        products=products
    )

#-------------------ADD TO CART-----------------
@app.route('/add_to_cart/<int:id>')
def add_to_cart(id):

    cur = mysql.connection.cursor()

    cur.execute(
        "SELECT product_name, price, image FROM addproduct WHERE id=%s",
        (id,)
    )

    product = cur.fetchone()

    cur.execute(
        "INSERT INTO cart(product_name, price, image) VALUES(%s,%s,%s)",
        (product[0], product[1], product[2])
    )

    mysql.connection.commit()
    cur.close()

    return redirect(url_for('cart'))
#---------------------CART---------------------
@app.route('/cart')
def cart():

    cur = mysql.connection.cursor()

    cur.execute("SELECT * FROM cart")

    data = cur.fetchall()

    cur.close()

    return render_template('cart.html', value=data)


#-------------------REMOVE FROM CART------------------
@app.route('/remove_cart/<int:id>')
def remove_cart(id):

    cur = mysql.connection.cursor()

    cur.execute("DELETE FROM cart WHERE id=%s", (id,))

    mysql.connection.commit()
    cur.close()

    return redirect(url_for('cart'))

#-----------------------HOME----------------
@app.route('/')
def home():
    return render_template('home.html')


#-------------------TO SHOW ALL PRODUCTS-----------
@app.route('/all_products')
def all_products():

    cur = mysql.connection.cursor()

    cur.execute("SELECT * FROM addproduct")

    products = cur.fetchall()

    cur.close()

    return render_template(
        'view_products.html',
        products=products
    )


#-------------------------OTP-------------------
@app.route('/signup')
def signup():
    return render_template('signup.html')


@app.route('/send_otp', methods=['POST'])
def send_otp():

    contact = request.form['contact']

    otp = randint(1000,9999)

    session['otp'] = otp
    session['contact'] = contact

    print("OTP =", otp)

    return render_template('verify_otp.html')
#--------------------------VERIFY OTP--------------
@app.route('/verify_otp', methods=['POST'])
def verify_otp():

    user_otp = request.form['otp']

    if int(user_otp) == session['otp']:

        cur = mysql.connection.cursor()

        cur.execute(
            "INSERT INTO tbl_userregister(contact) VALUES(%s)",
            (session['contact'],)
        )

        mysql.connection.commit()
        cur.close()

        return "<h2>Account Created Successfully</h2>"

    else:
        return "<h2>Invalid OTP</h2>"

#-------------------CHECKOUT----------------------
@app.route('/checkout/<int:id>')
def checkout(id):

    cur = mysql.connection.cursor()

    cur.execute(
        "SELECT * FROM addproduct WHERE id=%s",
        (id,)
    )

    product = cur.fetchone()

    cur.close()

    return render_template(
        'checkout.html',
        product=product
    )

#---------------------PLACE ORDER----------
@app.route('/place_order', methods=['POST'])
def place_order():

    product_id = request.form['product_id']
    payment = request.form['payment']

    cur = mysql.connection.cursor()

    cur.execute(
        "INSERT INTO orders(product_id,payment_method) VALUES(%s,%s)",
        (product_id,payment)
    )

    mysql.connection.commit()
    cur.close()

    return render_template('order_success.html')

#--------------------ORDER HISTORY-----------
@app.route('/order_history')
def order_history():

    cur = mysql.connection.cursor()

    cur.execute("""
        SELECT o.id,
               p.Product_name,
               p.price,
               o.payment_method
        FROM orders o
        JOIN addproduct p
        ON o.product_id = p.id
    """)

    data = cur.fetchall()

    cur.close()

    return render_template(
        'order_history.html',
        value=data
    )

#-------------------------SEARCH------------
@app.route('/search')
def search():

    keyword = request.args.get('q')

    cur = mysql.connection.cursor()

    cur.execute(
        """
        SELECT * FROM addproduct
        WHERE Product_name LIKE %s
        OR category LIKE %s
        """,
        ('%' + keyword + '%', '%' + keyword + '%')
    )

    products = cur.fetchall()

    cur.close()

    return render_template(
        'view_products.html',
        products=products
    )

# ------------------ RUN APP ------------------
if __name__ == '__main__':
    app.run(debug=True)
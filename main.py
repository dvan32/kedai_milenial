from flask import Flask
from flask import request, redirect, url_for, session, render_template
import pyrebase

app = Flask(__name__)
@app.route('/')
def index():
    if 'user' in session:
        return render_template('/user/index.html', user = session['user'])
    else:
        return render_template('index.html')
@app.route('/login', methods=['POST','GET'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username != None and password != None:
            session['user'] = username
            return redirect(url_for('index'))
        else:
            return render_template('/user/login.html', error='Username or password wrong.')
    else:
        return render_template('/user/login.html')
@app.route('/register',methods=['POST','GET'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        if username != None and email != None and password != None:
            data = {
                'username':username,
                'email':email,
                'password':password
            }
            session['user'] = username
            return render_template('/user/index.html', user = session['user'])
        else:
            return render_template('/user/register.html', error = 'Invalid credentials')
    else:
        return render_template('/user/register.html')

@app.route('/admin', methods=['POST','GET'])
def admin():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username == 'admin' and password == 'admin123':
            session['admin'] = username
            return redirect(url_for('admin'))
        else:
            return render_template('/admin/login.html', error='Invalid credentials')
    else:
        return render_template('/admin/login.html')

@app.route('/upload_menu', methods=['POST','GET'])
def upload_menu():
    if 'admin' in session:
        if request.method == 'POST':
            prod_name = request.form['name']
            prod_price = request.form['price']
            prod_img = request.form['image']
            prod_tag = request.form['title']
            prod_stock = request.form['stock']
            data = {
                'uploader':session['admin'],
                'product':{
                    'name':prod_name,
                    'image':prod_img,
                    'price':prod_price,
                    'tag':prod_tag,
                    'stock':prod_stock
                }
            }
            return data
        else:
            return render_template('/admin/upload.html')
    else:
        return render_template('/admin/index.html')
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

if __name__=='__main__':
    app.run(debug=True)

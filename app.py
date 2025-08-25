from flask import Flask,jsonify,render_template,request,redirect,url_for,session
from flask_sqlalchemy import SQLAlchemy
from utils import register,create_connection,login,get_api_key,chat_bot
app=Flask(__name__)
app.secret_key="niti6025"
app.config['SQLALCHEMY_DATABASE_URI']='mysql+mysqlconnector://root:@localhost:3306/user_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False
#username=input("Enter username:")
#password=input("Enter password:")
@app.route('/')
def index():
    return render_template('index.html')
@app.route('/register_user',methods=['GET','POST'])
def register_user():
    if request.method=='POST':
        username=request.form.get('username')
        password=request.form.get('password')
        result=register(username,password)
        if result=="username already exists":
            return render_template('register.html',message=result)
        else:
            return redirect(url_for('login_user'))
    return render_template('register.html')
@app.route('/login_user',methods=['GET','POST'])
def login_user():
    if request.method=='POST':
        username=request.form.get('username')
        password=request.form.get('password')
        connection=create_connection()
        user=login(username,password,connection)
        if user:
            session['username']=username
            return redirect(url_for("chat"))
        #if login(username,password,connection):
            return redirect("chat.html")
        else:
            return render_template('login.html',message='Invalid usernmae or password')
    return render_template('login.html')
@app.route('/chat',methods=['POST','GET'])
def chat():
    response=""
    if "username" not in session:
        return redirect(url_for("login_user"))
    if request.method=='POST':
        prompt=request.form.get("prompt")
        api_key=get_api_key()
        response=chat_bot(prompt,api_key)
    return render_template("chat.html",response=response)
#register(username,password)
if __name__=='__main__':
    app.run(debug=True)
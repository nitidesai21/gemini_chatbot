from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine,MetaData,text
from sqlalchemy.engine import URL
from sqlalchemy import text
from sqlalchemy import create_engine, Column, Integer, String,Select
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
import os
import google.generativeai as genai
load_dotenv()
def create_connection():
    connection_string=URL.create(drivername="mysql+mysqlconnector",username="root",password="",host="localhost",port=3306,database="user_db")
    db=create_engine(connection_string)
    session= sessionmaker(db)
    meta_data_obj=MetaData()
    #meta_data_obj.reflect(db)
    return db,meta_data_obj
    #select_query=Select(meta_data_obj.tables['users'])
def register(username,password):
    db,metadata=create_connection()
    with db.connect() as conn:
        exist_user=conn.execute(text("select*from users where username=:u"),{'u':username}).fetchone()
        if exist_user:
            return "username already exists"
        else:
            conn.execute(text("insert into users (username,password) values (:u,:p)"),{'u':username,'p':password})
            conn.commit()
            return "user register successfully"
        
def login(username,password,connection):
    db,metadata=create_connection()
    with db.connect() as conn:
        return conn.execute(text("select*from users where username=:u and password=:p"),{'u':username,'p':password}).fetchone()
def get_api_key():
    return os.getenv("api_key")
def chat_bot(prompt,api_key):
    genai.configure(api_key=api_key)
    model=genai.GenerativeModel('gemini-2.5-flash')
    response=model.generate_content(prompt)
    return response.text
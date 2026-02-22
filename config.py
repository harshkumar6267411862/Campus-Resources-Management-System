import os

class Config:
    SECRET_KEY = 'supersecretkey'
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:$Trawhats@localhost/campus_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
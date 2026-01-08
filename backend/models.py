from extension import db
from datetime import datetime,timedelta

class User(db.Model):
    id = db.Column(db.Integer,primary_key=True,nullable=False)
    username = db.Column(db.String,unique=True)
    password = db.Column(db.String)
    email = db.Column(db.String)
    date = db.Column(db.DateTime,default=datetime.now().strftime("%B-%A-%y"))
    def __str__(self):
        return self.username
    
class Temporary_User(db.Model):
    id = db.Column(db.Integer,primary_key=True,nullable=False)
    username = db.Column(db.String,)
    password = db.Column(db.String)
    email = db.Column(db.String)
    def __str__(self):
        return self.username  
    
class Otp(db.Model):
    id = db.Column(db.Integer,primary_key=True,nullable=False)
    username = db.Column(db.String,)
    otp = db.Column(db.Integer)
    expire = db.Column(db.DateTime)
    def __str__(self):
        return self.username
    
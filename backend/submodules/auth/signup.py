from flask import Blueprint,request,session,render_template,jsonify,current_app
from models import User,Temporary_User,Otp
from extension import bcrypt,mail,Message,db
from datetime import datetime,timedelta
import os,random,json

signup = Blueprint('signup',__name__)
@signup.route('/signup',methods=["POST","GET"])
def register():
    if request.method == "POST":
        body = request.get_json()
        username = body["username"]
        email = body["email"]
        password = str(body["password"])
        hashed_password = bcrypt.generate_password_hash(password).decode()
        message = Message(
            subject="Verification Code",
            recipients=[email],
            sender=current_app.config["MAIL_USERNAME"]
        )
        otp = f"{random.randint(0, 999999):06d}"
        expire = datetime.utcnow() + timedelta(minutes=5)
        otp_insert = Otp(username=username,otp=str(otp),expire=expire)
        temp_user = Temporary_User(username=username,email=email,password=hashed_password)
        db.session.add_all([temp_user,otp_insert])
        db.session.commit()
        message.html = render_template('otp.html',otp=otp,username=username)
        try:
            mail.send(message)
        except Exception as e:
            print(e)    
        response = {
            "status": "pending",
            "server": {
                "message": f"OTP code sent to username {username}"
            }
        }
        session["temp_user"] = username
        return jsonify(response)
    return jsonify({'page':'Registraion'})



        

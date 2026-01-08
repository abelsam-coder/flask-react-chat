from flask import Blueprint,request,session,jsonify
from models import User,Temporary_User,Otp
from extension import db
from datetime import datetime

verify_blueprint = Blueprint('verify_blueprint',__name__)
@verify_blueprint.route('/verify/otp',methods=['POST',"GET"])
def verify_otp():
    if request.method == "POST":
        otp = request.get_json()["otp"]
        username = session.get('temp_user')
        if username:
            otp_db = Otp.query.filter_by(username=username).first()
            if datetime.utcnow() < otp_db.expire:
                if otp == otp_db.otp:
                    date = datetime.utcnow()
                    user_infp = Temporary_User.query.filter_by(username=username).first()
                    register = User(username=user_infp.username,password=user_infp.password,email=user_infp.email,date=date)
                    db.session.add(register)
                    db.session.commit()
                    session["username"] = username
                    return jsonify({
                        'server':{
                            'message':'Registered successfully'
                        }
                    })    
                else:
                    return jsonify({
                        'server':{
                            'message':'Incorrect otp code'
                        }
                    }) 
                

            else:
                return jsonify({
                        'server':{
                            'message':'Otp code is expired please try again'
                        }
                    })     
        else:
            return jsonify({
                    'server':{
                        'message':'NO session found please try again'
                    }
                })           
    return jsonify({"page":"otp_verification"})
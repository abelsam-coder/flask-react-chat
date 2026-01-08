from flask import Flask,request,make_response,session
from flask_socketio import SocketIO,send,emit,join_room,leave_room,close_room
from flask_cors import CORS
from flask_mail import Mail,Message
from flask_session import Session
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from dotenv import load_dotenv
from datetime import datetime
from setting import Setting
from extension import bcrypt,db,mail
from submodules.auth.signup import signup
from submodules.auth.verify_otp import verify_blueprint
import os

load_dotenv()
app = Flask(__name__,template_folder="../template")
app.config.from_object(Setting)
app.register_blueprint(signup)
app.register_blueprint(verify_blueprint)


db.init_app(app)
Migrate(app,db)
bcrypt.init_app(app)
mail.init_app(app)
CORS()
sock = SocketIO(app)

import models

if __name__ == "__main__":
    sock.run(app,port=1000,debug=True)        
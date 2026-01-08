from flask_bcrypt import Bcrypt,check_password_hash,generate_password_hash
from flask_sqlalchemy import SQLAlchemy
from flask_mail import Mail,Message
db = SQLAlchemy()
bcrypt = Bcrypt()
mail = Mail()
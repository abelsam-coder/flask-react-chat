import os
from dotenv import load_dotenv

load_dotenv()

class Setting:
    MAIL_SERVER = 'smtp.gmail.com'
    MAIL_PORT = int(os.getenv("MAIL_PORT", 587))  # default to 587 if not set
    MAIL_USERNAME = os.getenv('MAIL_USERNAME')
    MAIL_PASSWORD = os.getenv('APP_PASSWORD')
    MAIL_USE_TLS=True
    SECRET_KEY=os.getenv('SECRET_KEY')
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URI')

from app import routes, models
import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

db_folder = os.path.join(os.path.dirname(__file__), 'data')
os.makedirs(db_folder, exist_ok=True)


db_file = os.path.join(db_folder, 'superheroes.db')
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_file}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


db = SQLAlchemy(app)

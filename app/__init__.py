from app import models
import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

# Create Flask app
app = Flask(__name__)

# Ensure data folder exists
db_folder = os.path.join(os.path.dirname(__file__), 'data')
os.makedirs(db_folder, exist_ok=True)

# Absolute path to SQLite database
db_file = os.path.join(db_folder, 'superheroes.db')
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_file}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize SQLAlchemy
db = SQLAlchemy(app)

# Import models to register them with SQLAlchemy

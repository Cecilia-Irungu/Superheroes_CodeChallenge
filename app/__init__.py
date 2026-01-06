import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def create_app():
    app = Flask(__name__)

    # ensure data folder exists
    db_folder = os.path.join(os.path.dirname(__file__), 'data')
    os.makedirs(db_folder, exist_ok=True)

    db_file = os.path.join(db_folder, 'superheroes.db')
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_file}'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    from app import routes, models  # import AFTER app is created

    return app

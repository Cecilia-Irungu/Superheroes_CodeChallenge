import os
from config import app, db
from models import Hero, Power, HeroPower

with app.app_context():

    db.create_all()
    print("Tables created successfully!")

    db_path = os.path.abspath("superheroes.db")
    print("Database file path:", db_path)

    print("Tables SQLAlchemy knows about:", db.metadata.tables.keys())

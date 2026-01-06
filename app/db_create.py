from config import app, db
from models import Hero, Power, HeroPower

with app.app_context():
    db.create_all()
    print("Tables created successfully!")

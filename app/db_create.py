import os
from app import app, db

db_folder = os.path.join(os.path.dirname(__file__), 'data')
os.makedirs(db_folder, exist_ok=True)

db_file = os.path.join(db_folder, 'superheroes.db')
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_file}'


with app.app_context():
    db.create_all()
    print(f"Database created at {db_file}")

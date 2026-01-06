import os
from app import db, app  # Make sure your Flask app is imported correctly

# Get the absolute path to the folder containing this script
basedir = os.path.abspath(os.path.dirname(__file__))

# Define the folder and database file
db_folder = os.path.join(basedir, 'data')
db_file = os.path.join(db_folder, 'superheroes.db')

# Create the folder if it doesn't exist
os.makedirs(db_folder, exist_ok=True)

# Update the app config to use the absolute path for SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_file}'

# Create all tables
with app.app_context():
    db.create_all()
    print(f"Database created successfully at {db_file}")

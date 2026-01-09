# Superheroes API

## Description
This is a Flask REST API for tracking heroes and their superpowers. The API allows users to view heroes, view powers, update power descriptions, and assign powers to heroes with a specified strength.

This project demonstrates the use of RESTful routes, SQLAlchemy relationships, validations, and JSON serialization.

## Technologies Used
- Python
- Flask
- Flask SQLAlchemy
- SQLite
- Postman

## Setup Instructions

### 1. Clone the Repository
git clone <your-private-repo-url>  
cd Superheroes-CodeChallenge/app

### 2. Install Dependencies
pipenv install  
pipenv shell

### 3. Create the Database
python -m app.db_create

### 4. Seed the Database
python -m app.seed

### 5. Start the Server
python -m flask --app app.app run

The server will run on:
http://127.0.0.1:5000

## Models and Relationships

### Hero
- Has many Powers through HeroPower

### Power
- Has many Heroes through HeroPower
- Description must be present and at least 20 characters long

### HeroPower
- Belongs to a Hero
- Belongs to a Power
- Strength must be one of:
  - Strong
  - Weak
  - Average

Cascade deletes are enabled so that related HeroPower records are removed when a Hero or Power is deleted.

## API Endpoints

### GET /heroes
Returns a list of all heroes.

### GET /heroes/:id
Returns a single hero and their associated powers.  
Error Response:  
{ "error": "Hero not found" }

### GET /powers
Returns a list of all powers.

### GET /powers/:id
Returns a single power.  
Error Response:  
{ "error": "Power not found" }

### PATCH /powers/:id
Updates an existing power description.  
Request Body:  
{ "description": "Updated description with at least 20 characters" }  
Error Response:  
{ "errors": ["validation errors"] }

### POST /hero_powers
Creates a new HeroPower and assigns a power to a hero.  
Request Body:  
{ "strength": "Average", "power_id": 1, "hero_id": 3 }  
Error Response:  
{ "errors": ["validation errors"] }

## Validations
- Power description must be at least 20 characters long
- HeroPower strength must be either Strong, Weak, or Average

## Testing
A Postman collection is included to test all API endpoints.

### How to Import the Postman Collection
1. Open Postman
2. Click Import
3. Select Upload Files
4. Upload challenge-2-superheroes.postman_collection.json
5. Run the requests to verify the API functionality

## Author
Cecilia Irungu Njoki

## License
This project is for educational purposes only.

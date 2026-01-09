from app import create_app, db
from app.models import Hero, Power, HeroPower

app = create_app()

with app.app_context():
    # Clear existing data
    Hero.query.delete()
    Power.query.delete()
    HeroPower.query.delete()

    # Create heroes
    batman = Hero(name="Bruce Wayne", super_name="Batman")
    superman = Hero(name="Clark Kent", super_name="Superman")

    # Create powers
    flight = Power(
        name="Flight", description="Allows the hero to fly through the air effortlessly at incredible speeds.")
    strength = Power(
        name="Strength", description="Gives the hero extraordinary physical power beyond normal human limits.")

    db.session.add_all([batman, superman, flight, strength])
    db.session.commit()

    # Link heroes & powers
    hp1 = HeroPower(hero_id=batman.id, power_id=strength.id, strength="Strong")
    hp2 = HeroPower(hero_id=superman.id,
                    power_id=flight.id, strength="Average")

    db.session.add_all([hp1, hp2])
    db.session.commit()

    print("Database seeded successfully!")

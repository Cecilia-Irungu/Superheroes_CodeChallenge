from config import app, db
from models import Hero, Power, HeroPower

with app.app_context():
    HeroPower.query.delete()
    Hero.query.delete()
    Power.query.delete()

    hero1 = Hero(name="Kamala Khan", super_name="Ms. Marvel")
    hero2 = Hero(name="Bruce Wayne", super_name="Batman")

    power1 = Power(name="Super Strength",
                   description="Gives the hero superhuman strength")
    power2 = Power(name="Invisibility",
                   description="Allows the hero to become invisible")

    db.session.add_all([hero1, hero2, power1, power2])
    db.session.commit()

    hp1 = HeroPower(hero_id=hero1.id, power_id=power1.id, strength="Strong")
    hp2 = HeroPower(hero_id=hero2.id, power_id=power2.id, strength="Weak")

    db.session.add_all([hp1, hp2])
    db.session.commit()

    print("Database seeded successfully!")

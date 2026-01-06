from app import app, db
from app.models import Hero, Power, HeroPower

with app.app_context():
    Hero.query.delete()
    Power.query.delete()
    HeroPower.query.delete()

    h1 = Hero(name="Bruce Wayne", super_name="Batman")
    h2 = Hero(name="Clark Kent", super_name="Superman")

    p1 = Power(name="Flight", description="Allows the hero to fly")
    p2 = Power(name="Strength", description="Gives superhuman strength")

    db.session.add_all([h1, h2, p1, p2])
    db.session.commit()

    hp1 = HeroPower(hero_id=h1.id, power_id=p2.id, strength="Strong")
    hp2 = HeroPower(hero_id=h2.id, power_id=p1.id, strength="Average")

    db.session.add_all([hp1, hp2])
    db.session.commit()

    print("Database seeded!")

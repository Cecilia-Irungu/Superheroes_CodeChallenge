from flask import Blueprint, request, jsonify
from app import db
from app.models import Hero, Power, HeroPower

bp = Blueprint("api", __name__)


@bp.route("/")
def home():
    return jsonify({"message": "Superheroes API up and running!"})


@bp.route("/heroes", methods=["GET"])
def get_heroes():
    heroes = Hero.query.all()
    return jsonify([hero.to_dict() for hero in heroes]), 200


@bp.route("/heroes/<int:id>", methods=["GET"])
def get_hero(id):
    hero = Hero.query.get(id)
    if not hero:
        return jsonify({"error": "Hero not found"}), 404
    return jsonify(hero.to_dict()), 200


@bp.route("/powers", methods=["GET"])
def get_powers():
    powers = Power.query.all()
    return jsonify([power.to_dict() for power in powers]), 200


@bp.route("/powers/<int:id>", methods=["GET"])
def get_power(id):
    power = Power.query.get(id)
    if not power:
        return jsonify({"error": "Power not found"}), 404
    return jsonify(power.to_dict()), 200


@bp.route("/powers/<int:id>", methods=["PATCH"])
def update_power(id):
    power = Power.query.get(id)
    if not power:
        return jsonify({"error": "Power not found"}), 404

    data = request.get_json()

    description = data.get("description")
    if description and len(description) < 20:
        return jsonify({"errors": ["description must be at least 20 characters"]}), 400

    if description:
        power.description = description

    db.session.commit()
    return jsonify(power.to_dict()), 200


@bp.route("/hero_powers", methods=["POST"])
def create_hero_power():
    data = request.get_json()

    strength = data.get("strength")
    power_id = data.get("power_id")
    hero_id = data.get("hero_id")

    if strength not in ["Strong", "Weak", "Average"]:
        return jsonify({"errors": ["Invalid strength"]}), 400

    hero = Hero.query.get(hero_id)
    power = Power.query.get(power_id)

    if not hero or not power:
        return jsonify({"error": "Hero or Power not found"}), 404

    hero_power = HeroPower(
        strength=strength,
        hero_id=hero_id,
        power_id=power_id
    )

    db.session.add(hero_power)
    db.session.commit()

    return jsonify(hero.to_dict()), 201

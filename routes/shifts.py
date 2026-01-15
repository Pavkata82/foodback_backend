from flask import Blueprint, request, jsonify
from models import Shift
from extensions import db

shifts_bp = Blueprint('shifts', __name__)

@shifts_bp.route('/', methods=['GET'])
def get_shifts():
    shifts = Shift.query.all()
    return jsonify([s.to_dict() for s in shifts])

@shifts_bp.route('/', methods=['POST'])
def add_shift():
    data = request.get_json()
    title = data.get('title')
    date = data.get('date')
    location = data.get('location', '')
    users_needed = data.get('users_needed')

    if not title or not date or users_needed is None:
        return jsonify({"error": "title, date, and users_needed are required"}), 400

    shift = Shift(title=title, date=date, location=location, users_needed=users_needed)
    db.session.add(shift)
    db.session.commit()
    return jsonify(shift.to_dict()), 201

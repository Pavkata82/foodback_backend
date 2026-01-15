from flask import Blueprint, request, jsonify
from models import Shift, User, ShiftsUsers
from extensions import db

shifts_users_bp = Blueprint('shifts_users', __name__)

@shifts_users_bp.route('/', methods=['POST'])
def add_user_to_shift():
    data = request.get_json()
    user_id = data.get('user_id')
    shift_id = data.get('shift_id')

    if not user_id or not shift_id:
        return jsonify({"error": "user_id and shift_id are required"}), 400

    if not User.query.get(user_id):
        return jsonify({"error": "User not found"}), 404

    if not Shift.query.get(shift_id):
        return jsonify({"error": "Shift not found"}), 404

    # Check for duplicate
    if ShiftsUsers.query.filter_by(user_id=user_id, shift_id=shift_id).first():
        return jsonify({"error": "User already assigned to this shift"}), 400

    link = ShiftsUsers(user_id=user_id, shift_id=shift_id)
    db.session.add(link)
    db.session.commit()
    return jsonify({"message": "User added to shift"}), 201

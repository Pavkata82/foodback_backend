from flask import Blueprint, request, jsonify
from models import Announcement, User
from extensions import db

announcements_bp = Blueprint('announcements', __name__)

@announcements_bp.route('/', methods=['GET'])
def get_announcements():
    announcements = Announcement.query.all()
    return jsonify([a.to_dict() for a in announcements])

@announcements_bp.route('/', methods=['POST'])
def add_announcement():
    data = request.get_json()
    author_id = data.get('author_id')
    title = data.get('title')
    description = data.get('description', '')
    posted_date = data.get('posted_date')

    if not author_id or not title or not posted_date:
        return jsonify({"error": "author_id, title and posted_date are required"}), 400

    if not User.query.get(author_id):
        return jsonify({"error": "Author not found"}), 404

    ann = Announcement(author_id=author_id, title=title, description=description, posted_date=posted_date)
    db.session.add(ann)
    db.session.commit()
    return jsonify(ann.to_dict()), 201

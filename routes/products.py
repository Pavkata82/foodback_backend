from flask import Blueprint, request, jsonify
from models import Product, Category
from extensions import db

products_bp = Blueprint('products', __name__)

@products_bp.route('/', methods=['GET'])
def get_products():
    products = Product.query.all()
    return jsonify([p.to_dict() for p in products])

@products_bp.route('/', methods=['POST'])
def add_product():
    data = request.get_json()
    name = data.get('name')
    quantity = data.get('quantity')
    category_id = data.get('category_id')
    expiry_date = data.get('expiry_date', None)

    if not name or quantity is None or not category_id:
        return jsonify({"error": "name, quantity and category_id are required"}), 400

    if not Category.query.get(category_id):
        return jsonify({"error": "Category not found"}), 404

    product = Product(name=name, quantity=quantity, category_id=category_id, expiry_date=expiry_date)
    db.session.add(product)
    db.session.commit()
    return jsonify(product.to_dict()), 201

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from extensions import db

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)   # <<< important!

    # import models so tables are registered
    from models import User, Announcement, Category, Product, Shift, ShiftsUsers
    with app.app_context():
        db.create_all()

    # Register routes
    from routes.users import users_bp
    from routes.announcements import announcements_bp
    from routes.categories import categories_bp
    from routes.products import products_bp
    from routes.shifts import shifts_bp
    from routes.shifts_users import shifts_users_bp
    from routes.auth import auth_bp

    app.register_blueprint(users_bp, url_prefix='/users')
    app.register_blueprint(announcements_bp, url_prefix='/announcements')
    app.register_blueprint(categories_bp, url_prefix='/categories')
    app.register_blueprint(products_bp, url_prefix='/products')
    app.register_blueprint(shifts_bp, url_prefix='/shifts')
    app.register_blueprint(shifts_users_bp, url_prefix='/shifts_users')
    app.register_blueprint(auth_bp, url_prefix='/auth')

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)

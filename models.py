from extensions import db

# -------------------
# Models
# -------------------

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String, unique=True, nullable=False)
    password = db.Column(db.String, nullable=False)
    role = db.Column(db.String, nullable=False)

    announcements = db.relationship('Announcement', backref='author', lazy=True)
    shifts = db.relationship('Shift', secondary='shifts_users', back_populates='users')

    def to_dict(self):
        return {"id": self.id, "username": self.username, "role": self.role}


class Announcement(db.Model):
    __tablename__ = 'announcements'
    id = db.Column(db.Integer, primary_key=True)
    author_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    title = db.Column(db.String, nullable=False)
    description = db.Column(db.String)
    posted_date = db.Column(db.String, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "author_id": self.author_id,
            "title": self.title,
            "description": self.description,
            "posted_date": self.posted_date
        }


class Category(db.Model):
    __tablename__ = 'categories'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String)

    products = db.relationship('Product', backref='category', lazy=True)

    def to_dict(self):
        return {"id": self.id, "name": self.name}


class Product(db.Model):
    __tablename__ = 'products'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    expiry_date = db.Column(db.String)
    category_id = db.Column(db.Integer, db.ForeignKey('categories.id'), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "quantity": self.quantity,
            "expiry_date": self.expiry_date,
            "category_id": self.category_id
        }


class Shift(db.Model):
    __tablename__ = 'shifts'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String, nullable=False)
    date = db.Column(db.String, nullable=False)
    location = db.Column(db.String)
    users_needed = db.Column(db.Integer, nullable=False)

    users = db.relationship('User', secondary='shifts_users', back_populates='shifts')

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "date": self.date,
            "location": self.location,
            "users_needed": self.users_needed,
            "users": [user.id for user in self.users]
        }


class ShiftsUsers(db.Model):
    __tablename__ = 'shifts_users'
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), primary_key=True)
    shift_id = db.Column(db.Integer, db.ForeignKey('shifts.id'), primary_key=True)

from utils.db import db
from flask_login import UserMixin

class User(UserMixin, db.Model):

    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100))

    email = db.Column(db.String(100), unique=True)

    password = db.Column(db.String(255))

    role = db.Column(
        db.Enum(
            "Fleet Manager",
            "Driver",
            "Safety Officer",
            "Financial Analyst"
        )
    )

    def get_id(self):
        return str(self.id)
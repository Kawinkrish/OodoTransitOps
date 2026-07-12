from app import db
from datetime import datetime


class Driver(db.Model):
    __tablename__ = "drivers"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    license_number = db.Column(db.String(50), unique=True, nullable=False)

    phone = db.Column(db.String(20), nullable=False)

    address = db.Column(db.String(200))

    experience = db.Column(db.Integer, default=0)

    status = db.Column(db.String(20), default="Available")

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    trips = db.relationship(
        "Trip",
        backref="driver",
        lazy=True,
        cascade="all, delete"
    )

    def __repr__(self):
        return f"<Driver {self.name}>"
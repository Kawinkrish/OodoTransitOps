from app import db
from datetime import datetime


class Vehicle(db.Model):
    __tablename__ = "vehicles"

    id = db.Column(db.Integer, primary_key=True)

    vehicle_number = db.Column(db.String(30), unique=True, nullable=False)

    vehicle_type = db.Column(db.String(50), nullable=False)

    brand = db.Column(db.String(50))

    model = db.Column(db.String(50))

    capacity = db.Column(db.Integer)

    status = db.Column(db.String(20), default="Available")

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    trips = db.relationship(
        "Trip",
        backref="vehicle",
        lazy=True,
        cascade="all, delete"
    )

    def __repr__(self):
        return f"<Vehicle {self.vehicle_number}>"
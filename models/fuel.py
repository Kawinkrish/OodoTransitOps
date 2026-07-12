from app import db
from datetime import datetime


class Fuel(db.Model):
    __tablename__ = "fuel"

    id = db.Column(db.Integer, primary_key=True)

    vehicle_id = db.Column(
        db.Integer,
        db.ForeignKey("vehicles.id"),
        nullable=False
    )

    litres = db.Column(
        db.Float,
        nullable=False
    )

    price_per_litre = db.Column(
        db.Float,
        nullable=False
    )

    total_cost = db.Column(
        db.Float,
        nullable=False
    )

    fuel_station = db.Column(
        db.String(100)
    )

    fuel_date = db.Column(
        db.Date,
        default=datetime.utcnow
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    # Relationship to Vehicle
    vehicle = db.relationship(
        "Vehicle",
        backref="fuel_records",
        lazy=True
    )

    def __repr__(self):
        return f"<Fuel {self.id}>"
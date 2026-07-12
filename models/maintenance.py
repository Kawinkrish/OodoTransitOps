from app import db
from datetime import datetime


class Maintenance(db.Model):
    __tablename__ = "maintenance"

    id = db.Column(db.Integer, primary_key=True)

    vehicle_id = db.Column(
        db.Integer,
        db.ForeignKey("vehicles.id"),
        nullable=False
    )

    issue = db.Column(
        db.String(255),
        nullable=False
    )

    description = db.Column(
        db.Text
    )

    cost = db.Column(
        db.Float,
        default=0
    )

    status = db.Column(
        db.String(30),
        default="Pending"
    )

    maintenance_date = db.Column(
        db.Date,
        default=datetime.utcnow
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    def __repr__(self):
        return f"<Maintenance {self.id}>"
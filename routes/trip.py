from flask import Blueprint, render_template
from flask_login import login_required
from models.trip import Trip

trips = Blueprint("trips", __name__, url_prefix="/trips")


@trips.route("/")
@login_required
def index():
    trips_list = Trip.query.order_by(Trip.id.desc()).all()
    return render_template(
        "trips.html",
        trips=trips_list
    )
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from app import db
from models.trip import Trip
from models.driver import Driver
from models.vehicle import Vehicle

trips = Blueprint("trips", __name__, url_prefix="/trips")


@trips.route("/")
@login_required
def index():
    trips_list = Trip.query.order_by(Trip.id.desc()).all()
    return render_template("trips.html", trips=trips_list)


@trips.route("/add", methods=["GET", "POST"])
@login_required
def add():

    drivers = Driver.query.all()
    vehicles = Vehicle.query.all()

    if request.method == "POST":

        trip = Trip(
            driver_id=int(request.form["driver_id"]),
            vehicle_id=int(request.form["vehicle_id"]),
            source=request.form["source"].strip(),
            destination=request.form["destination"].strip(),
            distance=float(request.form["distance"]),
            status=request.form["status"]
        )

        db.session.add(trip)
        db.session.commit()

        flash("Trip Added Successfully!", "success")

        return redirect(url_for("trips.index"))

    return render_template(
        "trip_add.html",
        drivers=drivers,
        vehicles=vehicles
    )


@trips.route("/edit/<int:id>", methods=["GET", "POST"])
@login_required
def edit(id):

    trip = Trip.query.get_or_404(id)

    drivers = Driver.query.all()
    vehicles = Vehicle.query.all()

    if request.method == "POST":

        trip.driver_id = int(request.form["driver_id"])
        trip.vehicle_id = int(request.form["vehicle_id"])
        trip.source = request.form["source"].strip()
        trip.destination = request.form["destination"].strip()
        trip.distance = float(request.form["distance"])
        trip.status = request.form["status"]

        db.session.commit()

        flash("Trip Updated Successfully!", "success")

        return redirect(url_for("trips.index"))

    return render_template(
        "trip_edit.html",
        trip=trip,
        drivers=drivers,
        vehicles=vehicles
    )


@trips.route("/delete/<int:id>")
@login_required
def delete(id):

    trip = Trip.query.get_or_404(id)

    db.session.delete(trip)
    db.session.commit()

    flash("Trip Deleted Successfully!", "danger")

    return redirect(url_for("trips.index"))
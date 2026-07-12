from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from app import db
from models.vehicle import Vehicle

vehicles = Blueprint("vehicles", __name__, url_prefix="/vehicles")


@vehicles.route("/")
@login_required
def index():
    vehicles_list = Vehicle.query.order_by(Vehicle.id.desc()).all()
    return render_template("vehicles.html", vehicles=vehicles_list)


@vehicles.route("/add", methods=["GET", "POST"])
@login_required
def add():

    if request.method == "POST":

        vehicle = Vehicle(
            vehicle_number=request.form["vehicle_number"],
            vehicle_type=request.form["vehicle_type"],
            brand=request.form["brand"],
            model=request.form["model"],
            capacity=request.form["capacity"],
            status=request.form["status"]
        )

        db.session.add(vehicle)
        db.session.commit()

        flash("Vehicle Added Successfully", "success")

        return redirect(url_for("vehicles.index"))

    return render_template("vehicle_add.html")


@vehicles.route("/edit/<int:id>", methods=["GET", "POST"])
@login_required
def edit(id):

    vehicle = Vehicle.query.get_or_404(id)

    if request.method == "POST":

        vehicle.vehicle_number = request.form["vehicle_number"]
        vehicle.vehicle_type = request.form["vehicle_type"]
        vehicle.brand = request.form["brand"]
        vehicle.model = request.form["model"]
        vehicle.capacity = request.form["capacity"]
        vehicle.status = request.form["status"]

        db.session.commit()

        flash("Vehicle Updated Successfully", "success")

        return redirect(url_for("vehicles.index"))

    return render_template("vehicle_edit.html", vehicle=vehicle)


@vehicles.route("/delete/<int:id>")
@login_required
def delete(id):

    vehicle = Vehicle.query.get_or_404(id)

    db.session.delete(vehicle)
    db.session.commit()

    flash("Vehicle Deleted Successfully", "danger")

    return redirect(url_for("vehicles.index"))
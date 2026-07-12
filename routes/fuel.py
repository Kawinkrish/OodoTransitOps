from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from app import db
from models.fuel import Fuel
from models.vehicle import Vehicle

fuel = Blueprint("fuel", __name__, url_prefix="/fuel")


@fuel.route("/")
@login_required
def index():
    fuel_records = Fuel.query.order_by(Fuel.id.desc()).all()
    return render_template("fuel.html", fuel=fuel_records)


@fuel.route("/add", methods=["GET", "POST"])
@login_required
def add():

    vehicles = Vehicle.query.all()

    if request.method == "POST":

        litres = float(request.form["litres"])
        price = float(request.form["price_per_litre"])

        record = Fuel(
            vehicle_id=request.form["vehicle_id"],
            litres=litres,
            price_per_litre=price,
            total_cost=litres * price,
            fuel_station=request.form["fuel_station"]
        )

        db.session.add(record)
        db.session.commit()

        flash("Fuel record added successfully!", "success")
        return redirect(url_for("fuel.index"))

    return render_template("fuel_add.html", vehicles=vehicles)


@fuel.route("/delete/<int:id>")
@login_required
def delete(id):

    record = Fuel.query.get_or_404(id)

    db.session.delete(record)
    db.session.commit()

    flash("Fuel record deleted.", "danger")

    return redirect(url_for("fuel.index"))
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from app import db
from models.driver import Driver

drivers = Blueprint("drivers", __name__, url_prefix="/drivers")


@drivers.route("/")
@login_required
def index():
    drivers_list = Driver.query.order_by(Driver.id.desc()).all()
    return render_template("drivers.html", drivers=drivers_list)


@drivers.route("/add", methods=["GET", "POST"])
@login_required
def add():

    if request.method == "POST":

        driver = Driver(
            name=request.form["name"],
            license_number=request.form["license_number"],
            phone=request.form["phone"],
            address=request.form["address"],
            experience=request.form["experience"],
            status=request.form["status"]
        )

        db.session.add(driver)
        db.session.commit()

        flash("Driver Added Successfully", "success")

        return redirect(url_for("drivers.index"))

    return render_template("driver_add.html")


@drivers.route("/edit/<int:id>", methods=["GET", "POST"])
@login_required
def edit(id):

    driver = Driver.query.get_or_404(id)

    if request.method == "POST":

        driver.name = request.form["name"]
        driver.license_number = request.form["license_number"]
        driver.phone = request.form["phone"]
        driver.address = request.form["address"]
        driver.experience = request.form["experience"]
        driver.status = request.form["status"]

        db.session.commit()

        flash("Driver Updated Successfully", "success")

        return redirect(url_for("drivers.index"))

    return render_template("driver_edit.html", driver=driver)


@drivers.route("/delete/<int:id>")
@login_required
def delete(id):

    driver = Driver.query.get_or_404(id)

    db.session.delete(driver)
    db.session.commit()

    flash("Driver Deleted Successfully", "danger")

    return redirect(url_for("drivers.index"))

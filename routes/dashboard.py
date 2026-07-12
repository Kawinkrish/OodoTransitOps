from flask import Blueprint, render_template
from flask_login import login_required

from models.driver import Driver
from models.vehicle import Vehicle
from models.trip import Trip
from models.fuel import Fuel
from models.maintenance import Maintenance
from models.expense import Expense

dashboard = Blueprint("dashboard", __name__)


@dashboard.route("/")
@login_required
def home():

    total_drivers = Driver.query.count()
    total_vehicles = Vehicle.query.count()
    total_trips = Trip.query.count()
    total_fuel = Fuel.query.count()
    total_maintenance = Maintenance.query.count()
    total_expenses = Expense.query.count()

    return render_template(
        "dashboard.html",
        total_drivers=total_drivers,
        total_vehicles=total_vehicles,
        total_trips=total_trips,
        total_fuel=total_fuel,
        total_maintenance=total_maintenance,
        total_expenses=total_expenses
    )
from flask import Blueprint, render_template
from flask_login import login_required
from models.fuel import Fuel

fuel = Blueprint("fuel", __name__, url_prefix="/fuel")


@fuel.route("/")
@login_required
def index():
    fuel_list = Fuel.query.order_by(Fuel.id.desc()).all()
    return render_template(
        "fuel.html",
        fuel=fuel_list
    )
from flask import Blueprint, render_template
from flask_login import login_required
from models.maintenance import Maintenance

maintenance = Blueprint("maintenance", __name__, url_prefix="/maintenance")


@maintenance.route("/")
@login_required
def index():
    maintenance_list = Maintenance.query.order_by(Maintenance.id.desc()).all()
    return render_template(
        "maintenance.html",
        maintenance=maintenance_list
    )
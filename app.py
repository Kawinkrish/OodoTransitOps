from flask import Flask, app
from config import Config

from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import LoginManager

db = SQLAlchemy()
bcrypt = Bcrypt()
login_manager = LoginManager()

login_manager.login_view = "auth.login"
login_manager.login_message_category = "warning"


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)

    # ===========================
    # Import Models
    # ===========================
    from models.user import User
    from models.driver import Driver
    from models.vehicle import Vehicle
    from models.trip import Trip
    from models.fuel import Fuel
    from models.maintenance import Maintenance

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # ===========================
    # Register Blueprints
    # ===========================
    from routes.auth import auth
    from routes.dashboard import dashboard
    from routes.driver import drivers
    from routes.vehicle import vehicles
    from routes.trip import trips
    from routes.fuel import fuel
    from routes.maintenance import maintenance

    app.register_blueprint(auth)
    app.register_blueprint(dashboard)
    app.register_blueprint(drivers)
    app.register_blueprint(vehicles)
    app.register_blueprint(trips)
    app.register_blueprint(fuel)
    app.register_blueprint(maintenance)
 

    with app.app_context():
        db.create_all()

    return app


app = create_app()

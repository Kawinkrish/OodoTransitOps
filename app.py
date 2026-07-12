from flask import Flask, render_template
from flask_login import login_required

from config import Config

from utils.db import db, bcrypt, login_manager

from routes.auth import auth

from models.user import User

app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)
bcrypt.init_app(app)
login_manager.init_app(app)


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


app.register_blueprint(auth)


@app.route("/")
@login_required
def dashboard():
    return render_template("dashboard.html")


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True, port=5001)
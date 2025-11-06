from flask import Flask
from extensions import db, migrate
from models import User, Patient

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.secret_key = "supersecret"

db.init_app(app)
migrate.init_app(app, db)

from routes import app_routes
app.register_blueprint(app_routes)

if __name__ == "__main__":
    app.run(debug=True)

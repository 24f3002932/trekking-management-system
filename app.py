from flask import Flask
from werkzeug.security import generate_password_hash
import config

app = Flask(__name__)
app.config.from_object(config)

from models import db, User

db.init_app(app)

from routes.auth import auth_bp
from routes.admin import admin_bp

with app.app_context():
    db.create_all()
    if not User.query.filter_by(role="admin").first():
        admin = User(
            name="Admin",
            email="admin@trek.com",
            passhash=generate_password_hash("admin123"),
            role="admin",
            is_approved=True,
        )
        db.session.add(admin)
        db.session.commit()

app.register_blueprint(auth_bp)
app.register_blueprint(admin_bp)

if __name__ == "__main__":

    app.run(debug=True)
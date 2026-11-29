from flask import Flask
import config

app = Flask(__name__)
app.config.from_object(config)

from models import db
from seed import seed_dummy_data
db.init_app(app)


from routes.auth import auth_bp
from routes.admin import admin_bp
from routes.staff import staff_bp
from routes.user import user_bp

with app.app_context():
    db.create_all()
    seed_dummy_data()

app.register_blueprint(auth_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(staff_bp)
app.register_blueprint(user_bp)

if __name__ == "__main__":

    app.run(debug=True)
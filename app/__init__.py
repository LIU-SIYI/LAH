
from flask import Flask
from config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize DB
    from app.models.database import db
    db.load(app.config['DATA_FILE'])

    # Register Blueprints
    from app.routes import main
    app.register_blueprint(main)

    return app

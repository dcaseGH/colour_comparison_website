from flask import Flask
from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()

COLOURS = [
    {"name": "Coral", "hex_value": "#FF6B5E"},
    {"name": "Amber", "hex_value": "#F5B942"},
    {"name": "Gold", "hex_value": "#F2D95C"},
    {"name": "Fern", "hex_value": "#67A96B"},
    {"name": "Teal", "hex_value": "#36A3A5"},
    {"name": "Sky", "hex_value": "#66A8E8"},
    {"name": "Cobalt", "hex_value": "#3F63C8"},
    {"name": "Violet", "hex_value": "#8A63C9"},
    {"name": "Rose", "hex_value": "#C95F87"},
    {"name": "Charcoal", "hex_value": "#4A4A4A"},
]


def create_app(test_config=None):
    app = Flask(__name__, template_folder="../templates", static_folder="../static")
    app.config.update(
        SECRET_KEY="local-development-only",
        SQLALCHEMY_DATABASE_URI="sqlite:///colour_voting.sqlite3",
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
    )
    if test_config:
        app.config.update(test_config)

    db.init_app(app)

    from . import models
    from .routes import register_routes

    with app.app_context():
        db.create_all()
        seed_colours()

    register_routes(app)
    return app


def seed_colours():
    from .models import Colour

    if Colour.query.count() == 0:
        db.session.add_all([Colour(**colour) for colour in COLOURS])
        db.session.commit()
    elif Colour.query.count() != 10:
        raise RuntimeError("Expected exactly ten configured colours")

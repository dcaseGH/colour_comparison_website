from datetime import datetime, timezone

from . import db


class Colour(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    hex_value = db.Column(db.String(7), unique=True, nullable=False)


class Vote(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    selected_colour_id = db.Column(db.Integer, db.ForeignKey("colour.id"), nullable=False)
    unselected_colour_id = db.Column(db.Integer, db.ForeignKey("colour.id"), nullable=False)
    submission_id = db.Column(db.String(64), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))

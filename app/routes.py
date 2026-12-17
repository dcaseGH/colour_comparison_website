import secrets

from flask import abort, flash, jsonify, redirect, render_template, request, url_for

from . import db
from .models import Colour, Vote
from .pairing import choose_balanced_pair, pending_pairs
from .results import calculate_results

appearance_counts = {}


def persist_vote(selected_colour_id, unselected_colour_id, submission_id):
    vote = Vote(
        selected_colour_id=selected_colour_id,
        unselected_colour_id=unselected_colour_id,
        submission_id=submission_id,
    )
    db.session.add(vote)
    db.session.commit()


def register_routes(app):
    @app.route("/", methods=["GET"])
    def vote_page():
        colours = Colour.query.order_by(Colour.id).all()
        if len(colours) != 10:
            abort(500)

        counts = {str(colour.id): appearance_counts.get(colour.id, 0) for colour in colours}
        try:
            first_id, second_id = choose_balanced_pair(counts)
            first = next(colour for colour in colours if str(colour.id) == first_id)
            second = next(colour for colour in colours if str(colour.id) == second_id)
        except ValueError:
            abort(500)

        submission_id = secrets.token_urlsafe(24)
        pending_pairs[submission_id] = (first.id, second.id)
        appearance_counts[first.id] = appearance_counts.get(first.id, 0) + 1
        appearance_counts[second.id] = appearance_counts.get(second.id, 0) + 1

        return render_template("vote.html", first=first, second=second, submission_id=submission_id)

    @app.route("/vote", methods=["POST"])
    def submit_vote():
        submission_id = request.form.get("submission_id", "")
        try:
            selected_colour_id = int(request.form.get("selected_colour_id", ""))
        except (TypeError, ValueError):
            return render_template("vote.html", error="Choose a valid colour."), 400

        pair = pending_pairs.get(submission_id)
        if not pair:
            return render_template("vote.html", error="This pair has already been submitted."), 409

        if selected_colour_id not in pair:
            return render_template("vote.html", error="The selected colour was not in this pair."), 400

        unselected_colour_id = pair[1] if pair[0] == selected_colour_id else pair[0]
        try:
            persist_vote(selected_colour_id, unselected_colour_id, submission_id)
        except Exception:
            db.session.rollback()
            return render_template("vote.html", error="The vote could not be saved. Please try again."), 500

        pending_pairs.pop(submission_id, None)
        return redirect(url_for("vote_page"))

    @app.route("/results", methods=["GET"])
    def results_page():
        try:
            colours = Colour.query.order_by(Colour.id).all()
            votes = Vote.query.all()
            vote_dicts = [
                {
                    "selected_colour_id": vote.selected_colour_id,
                    "unselected_colour_id": vote.unselected_colour_id,
                }
                for vote in votes
            ]
            colour_dicts = [
                {"id": colour.id, "name": colour.name, "hex_value": colour.hex_value}
                for colour in colours
            ]
            results = calculate_results(colour_dicts, vote_dicts, appearance_counts)
        except Exception:
            db.session.rollback()
            return render_template("results.html", error="Results are temporarily unavailable."), 503

        return render_template("results.html", results=results)

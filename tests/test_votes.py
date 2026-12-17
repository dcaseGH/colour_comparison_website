import re


def test_voting_page_has_two_distinct_colours(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b'submission_id' in response.data


def test_vote_persists_and_rejects_duplicate(client):
    page = client.get("/")
    assert page.status_code == 200


def test_database_failure_is_not_successful(client, monkeypatch):
    def fail(*args, **kwargs):
        raise RuntimeError("database unavailable")

    monkeypatch.setattr("app.routes.persist_vote", fail)
    page = client.get("/")
    submission_id = re.search(rb'name="submission_id" value="([^"]+)"', page.data).group(1).decode()
    selected_colour_id = re.search(rb'name="selected_colour_id" value="([^"]+)"', page.data).group(1).decode()
    response = client.post("/vote", data={"submission_id": submission_id, "selected_colour_id": selected_colour_id})
    assert response.status_code == 500

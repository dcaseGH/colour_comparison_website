def test_voting_and_results_pages_have_text_and_status(client):
    vote_page = client.get("/")
    results_page = client.get("/results")
    assert b"Vote" in vote_page.data
    assert b"status" in vote_page.data
    assert b"Colour" in results_page.data

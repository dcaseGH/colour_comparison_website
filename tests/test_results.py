from app.results import calculate_results


def test_empty_results_include_all_colours():
    colours = [{"id": i, "name": f"Colour {i}", "hex_value": f"#{i:06X}"} for i in range(1, 11)]
    results = calculate_results(colours, [], {})
    assert len(results) == 10
    assert all(result["selection_count"] == 0 for result in results)
    assert all(result["overall_selection_share"] == 0 for result in results)


def test_result_percentages_use_votes_and_appearances():
    colours = [{"id": 1, "name": "Red", "hex_value": "#FF0000"}]
    votes = [{"selected_colour_id": 1}]
    appearances = {1: 2}
    result = calculate_results(colours, votes, appearances)[0]
    assert result["selection_count"] == 1
    assert result["overall_selection_share"] == 100.0
    assert result["pairwise_win_percentage"] == 50.0

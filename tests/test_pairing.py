from app.pairing import choose_balanced_pair


def test_pair_is_distinct():
    pair = choose_balanced_pair({"Red": 0, "Blue": 0}, lambda options: options[0])
    assert pair[0] != pair[1]


def test_balanced_pair_prefers_least_appeared_colours():
    appearances = {name: 5 for name in ("Red", "Blue", "Green")}
    appearances["Red"] = 0
    pair = choose_balanced_pair(appearances, lambda options: options[0])
    assert "Red" in pair

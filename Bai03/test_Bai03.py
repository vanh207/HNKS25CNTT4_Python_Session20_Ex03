from Bai03 import determine_winner
def test_team_a_wins():
    match = {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 0,
        "status": "Completed"
    }
    assert determine_winner(match) == "M01: T1 2-0 GenG | Kết quả: T1"

# Test case 2: Trận đấu hòa
def test_match_draw():
    match = {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 1,
        "score_b": 1,
        "status": "Completed"
    }
    assert determine_winner(match) == "M01: T1 1-1 GenG | Kết quả: Hòa"

# Test case 3: Trận đấu chưa diễn ra
def test_match_pending():
    match = {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 2,
        "status": "Pending"
    }
    assert determine_winner(match) == "M02: Trận đấu chưa diễn ra"
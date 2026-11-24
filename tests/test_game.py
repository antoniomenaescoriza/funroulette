
import json

import pytest

from app import game


@pytest.fixture
def players():
    return ["Anna", "Erik", "Sara"]


@pytest.fixture
def challenges():
    return {
         "enkla": [
            {"id": "enkla-001", "text": "Hoppa tre gånger."},
            {"id": "enkla-002", "text": "Sjung en sång."},
            {"id": "enkla-003", "text": "Gör en rolig min."}
        ],
        "sociala": [
            {"id": "sociala-001", "text": "Ge någon en komplimang."},
            {"id": "sociala-002", "text": "Berätta ett roligt minne."}
        ]

    }



def test_validate_players_returns_clean_names(players):
    result = game.validate_players(players)

    assert result == ["Antonio", "Erik", "Sara"]


def test_validate_players_removes_extra_spaces():
    result = game.validate_players([" Anna ", " Erik "])

    assert result == ["Anna", "Erik"]


def test_validate_players_requires_a_list():
    with pytest.raises(TypeError):
        game.validate_players("Anna")


def test_validate_players_requires_at_least_two_players():
    with pytest.raises(ValueError):
        game.validate_players(["Anna"])


def test_validate_players_rejects_empty_names():
    with pytest.raises(ValueError):
        game.validate_players(["Anna", " "])


def test_validate_players_rejects_duplicate_names():
    with pytest.raises(ValueError):
        game.validate_players(["Anna", "anna"])


def test_load_challenges_reads_json(tmp_path, monkeypatch):
    data = {
        "enkla": [
            {"id": "enkla-001", "text": "Hoppa tre gånger."}
        ],
        "roliga": [
            {"id": "roliga-001", "text": "Sjung en sång."}
        ],
        "sociala": [
            {"id": "sociala-001", "text": "Ge någon en komplimang."}
        ],
        "kreativa": [
            {"id": "kreativa-001", "text": "Rita något med slutna ögon."}
        ]
    }

    file_path = tmp_path / "challenges.json"
    file_path.write_text(
        json.dumps(data),
        encoding="utf-8"
    )

    monkeypatch.setattr(game, "CHALLENGES_FILE", file_path)

    result = game.load_challenges()

    assert result == data


def test_load_challenges_handles_missing_file(tmp_path, monkeypatch):
    missing_file = tmp_path / "missing.json"

    monkeypatch.setattr(game, "CHALLENGES_FILE", missing_file)

    with pytest.raises(FileNotFoundError):
        game.load_challenges()


def test_load_challenges_handles_invalid_json(tmp_path, monkeypatch):
    file_path = tmp_path / "invalid.json"
    file_path.write_text("{invalid json", encoding="utf-8")

    monkeypatch.setattr(game, "CHALLENGES_FILE", file_path)

    with pytest.raises(ValueError):
        game.load_challenges()


def test_validate_category_returns_challenges(challenges):
    result = game.validate_category("svåra", challenges)

    assert len(result) == 3


def test_validate_category_rejects_unknown_category(challenges):
    with pytest.raises(ValueError):
        game.validate_category("okänd", challenges)


def test_validate_category_rejects_empty_category():
    data = {"enkla": []}

    with pytest.raises(ValueError):
        game.validate_category("enkla", data)


def test_validate_category_rejects_wrong_format():
    data = {"enkla": "inte en lista"}

    with pytest.raises(TypeError):
        game.validate_category("enkla", data)



def test_draw_challenge_returns_player_and_challenge(players, challenges):
    result = game.draw_challenge(players, challenges, "enkla")

    assert result["player"] in players
    assert result["category"] == "enkla"
    assert result["challenge"] in challenges["enkla"]


def test_draw_again_avoids_previous_challenge(players, challenges):
    result = game.draw_again(
        players,
        challenges,
        "enkla",
        previous_id="enkla-001"
    )

    assert result["challenge"]["id"] != "enkla-001"


def test_draw_again_returns_valid_result(players, challenges):
    result = game.draw_again(players, challenges, "enkla")

    assert result["player"] in players
    assert result["challenge"] in challenges["enkla"]


def test_draw_again_reuses_only_challenge_if_necessary(players):
    data = {
        "enkla": [
            {"id": "enkla-001", "text": "Hoppa tre gånger."}
        ]
    }

    result = game.draw_again(
        players,
        data,
        "enkla",
        previous_id="enkla-001"
    )

    assert result["challenge"]["id"] == "enkla-001"



def test_skip_challenge_keeps_same_player_and_selects_another_challenge(players, challenges):
    result = game.skip_challenge(
        players,
        challenges,
        "enkla",
        current_player="Anna",
        current_id="enkla-001"
    )

    assert result["player"] == "Anna"
    assert result["challenge"]["id"] != "enkla-001"
    assert result["challenge"] in challenges["enkla"]


def test_skip_challenge_rejects_unknown_player(challenges):
    with pytest.raises(ValueError):
        game.skip_challenge(
            ["Anna", "Erik"],
            challenges,
            "enkla",
            current_player="Lisa",
            current_id="enkla-001"
        )

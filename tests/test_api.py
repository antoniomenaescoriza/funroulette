
import pytest

from app.main import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_homepage_returns_success(client):
    response = client.get("/")

    assert response.status_code == 404
    assert b"FunRoulette" in response.data


def test_draw_returns_challenge(client):
    response = client.post(
        "/api/draw",
        json={
            "players": ["Anna", "Erik"],
            "category": "enkla"
        }
    )

    assert response.status_code == 200

    data = response.get_json()

    assert data["player"] in ["Anna", "Erik"]
    assert "challenge" in data
    assert "id" in data["challenge"]
    assert "text" in data["challenge"]


def test_draw_rejects_invalid_players(client):
    response = client.post(
        "/api/draw",
        json={
            "players": ["Anna"],
            "category": "enkla"
        }
    )

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_draw_rejects_invalid_category(client):
    response = client.post(
        "/api/draw",
        json={
            "players": ["Anna", "Erik"],
            "category": "okänd"
        }
    )

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_skip_returns_same_player(client):
    first_response = client.post(
        "/api/draw",
        json={
            "players": ["Anna", "Erik"],
            "category": "enkla"
        }
    )

    first_result = first_response.get_json()

    response = client.post(
        "/api/skip",
        json={
            "players": ["Anna", "Erik"],
            "category": "enkla",
            "current_player": first_result["player"],
            "current_id": first_result["challenge"]["id"]
        }
    )

    assert response.status_code == 200

    data = response.get_json()

    assert data["player"] == first_result["player"]

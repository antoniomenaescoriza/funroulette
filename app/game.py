import json
import random
from pathlib import Path

CHALLENGES_FILE = Path(__file__).with_name("challenges.json")

REQUIRED_CATEGORIES = {
    "enkla",
    "roliga",
    "sociala",
    "kreativa"
}

def validate_players(players):
    """Validate and clean the list of player names."""

    if not isinstance(players, list):
        raise ValueError("Deltagarna måste anges som en lista.")

    cleaned_players = [
        player.strip()
        for player in players
        if isinstance(player, str) and player.strip() 
    ]

    if len(cleaned_players) != len(players):
        raise ValueError("Alla deltagare måste ha giltiga namn.")

    if len(cleaned_players) < 2:
        raise ValueError("Minst två deltagare krävs.")

    normalized_names = [name.casefold() for name in cleaned_players]

    if len(normalized_names) != len(set(normalized_names)):
        raise ValueError("Deltagarnamn får inte förekomma flera gånger.")

    return cleaned_players

def load_challenges():
    """Load challenges from the JSON file."""

    try:
        with CHALLENGES_FILE.open(encoding="utf-8") as file:
            challenges = json.load(file)

    except FileNotFoundError as error:
        raise FileNotFoundError(
            "Utmaningsfilen kunde inte hittas."
        ) from error

    except json.JSONDecodeError as error:
        raise ValueError(
            "Utmaningsfilen innehåller ogiltig JSON."
        ) from error


    return validate_challenges(challenges)


def validate_challenges(challenges):
    """Validate the structure and content of the challenge library."""

    if not isinstance(challenges, dict):
        raise ValueError("Utmaningsbiblioteket måste vara ett objekt.")

    if set(challenges.keys()) != REQUIRED_CATEGORIES:
        raise ValueError("Utmaningsbiblioteket måste innehålla exakt fyra giltiga kategorier.")

    all_ids = []

    for category, category_challenges in challenges.items():

        if not isinstance(category_challenges, list):
            raise ValueError("Varje kategori måste innehålla en lista.")

        if not category_challenges:
            raise ValueError("Kategorier får inte vara tomma.")

        for challenge in category_challenges:

            if not isinstance(challenge, dict):
                raise ValueError("Varje utmaning måste vara ett objekt.")

            if "id" not in challenge or "text" not in challenge:
                raise ValueError("Varje utmaning måste ha både id och text.")

            if not isinstance(challenge["id"], str) or not challenge["id"].strip():
                raise ValueError("Utmaningens id måste vara en giltig text.")

            challenge_id = challenge["id"].strip().casefold()

            all_ids.append(challenge_id)

            if not isinstance(challenge["text"], str) or not challenge["text"].strip():
                raise ValueError("Utmaningens text får inte vara tom.")

        

    if len(all_ids) != len(set(all_ids)):
        raise ValueError("Utmaningsbiblioteket innehåller dubbla ID:n.")

    return challenges


def validate_category(category, challenges):
    """Check that the selected category exists and contains challenges."""
    if not isinstance(category, str):
        raise ValueError("Kategorin måste anges som text.")

    if category not in challenges:
        raise ValueError("Ogiltig kategori.")

    if not isinstance(challenges[category], list):
        raise ValueError("Kategorin har felaktigt format.")

    if not challenges[category]:
        raise ValueError("Kategorin innehåller inga utmaningar.")

    return challenges[category]


def draw_challenge(players, challenges, category):
    """Choose a random player and challenge."""

    players = validate_players(players)
    category_challenges = validate_category(category, challenges)

    player = random.choice(players)
    challenge = random.choice(category_challenges)

    return {
        "player": player,
        "category": category,
        "challenge": challenge
    }


def draw_again(players, challenges, category, previous_id=None):
    """Draw a new challenge, avoiding the previous challenge if possible."""

    players = validate_players(players)
    category_challenges = validate_category(category, challenges)

    available = [
        challenge for challenge in category_challenges
        if challenge["id"] != previous_id
    ]

    if not available:
        available = category_challenges

    player = random.choice(players)
    challenge = random.choice(available)

    return {
        "player": player,
        "category": category,
        "challenge": challenge
    }



def skip_challenge(players, challenges, category, current_player, current_id):
    """Skip the current challenge while keeping the same player."""

    players = validate_players(players)
    category_challenges = validate_category(category, challenges)

    if current_player not in players:
        raise ValueError("Den aktuella deltagaren finns inte i deltagarlistan.")

    available = [
        challenge for challenge in category_challenges
        if challenge["id"] != current_id
    ]

    if not available:
        available = category_challenges

    challenge = random.choice(available)

    return {
        "player": current_player,
        "category": category,
        "challenge": challenge
    }


import json
import random
from pathlib import Path

CHALLENGES_FILE = Path(__file__).with_name("challenges.json")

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

    if not isinstance(challenges, dict):
        raise ValueError("Utmaningsbiblioteket måste vara ett objekt.")

    return challenges

def validate_category(category, challenges):
    """Check that the selected category exists and contains challenges."""

    if category not in challenges:
        raise ValueError("Ogiltig kategori.")

    if not isinstance(challenges[category], list):
        raise ValueError("Kategorin har felaktigt format.")

    if not challenges[category]:
        raise ValueError("Kategorin innehåller inga utmaningar.")

    return challenges[category]


def draw_social_partner(players, current_player):
    """Choose another player for a social challenge."""

    other_players = [
        player for player in players
        if player != current_player
    ]

    if not other_players:
        raise ValueError("Ingen annan deltagare finns tillgänglig.")

    return random.choice(other_players)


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


def skip_challenge(players, challenges, category, current_id):
    """Skip the current challenge and select another one."""

    return draw_again(
        players,
        challenges,
        category,
        previous_id=current_id
    )

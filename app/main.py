
from flask import Flask, jsonify, render_template, request

from app import game

app = Flask(
    __name__,
    template_folder="../templates",
    static_folder="../static"
)


@app.route("/")
def index():
    """Display the main game page."""
    return render_template("index.html")


@app.route("/api/draw", methods=["POST"])
def draw():
    """Draw a random challenge for a player."""
    data = request.get_json()

    if not data:
        return jsonify({"error": "Ingen data skickades."}), 400

    try:
        result = game.draw_challenge(
            data.get("players"),
            game.load_challenges(),
            data.get("category")
        )

        return jsonify(result)

    except (ValueError, FileNotFoundError) as error:
        return jsonify({"error": str(error)}), 400


@app.route("/api/draw-again", methods=["POST"])
def draw_again():
    """Draw another challenge."""
    data = request.get_json()

    if not data:
        return jsonify({"error": "Ingen data skickades."}), 400

    try:
        result = game.draw_again(
            data.get("players"),
            game.load_challenges(),
            data.get("category"),
            previous_id=data.get("previous_id")
        )

        return jsonify(result)

    except (ValueError, FileNotFoundError) as error:
        return jsonify({"error": str(error)}), 400



@app.route("/api/skip", methods=["POST"])
def skip():
    """Skip the current challenge while keeping the same player."""
    data = request.get_json()

    if not data:
        return jsonify({"error": "Ingen data skickades."}), 400

    try:
        result = game.skip_challenge(
            data.get("players"),
            game.load_challenges(),
            data.get("category"),
            current_player=data.get("current_player"),
            current_id=data.get("current_id")
        )

        return jsonify(result)

    except (ValueError, TypeError, FileNotFoundError) as error:
        return jsonify({"error": str(error)}), 400



if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

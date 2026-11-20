
const startButton = document.getElementById("start-button");
const skipButton = document.getElementById("skip-button");

const playersInput = document.getElementById("players");
const categorySelect = document.getElementById("category");
const resultArea = document.getElementById("result");

let currentChallengeId = null;
let currentPlayer = null;


function getPlayers() {
    return playersInput.value
        .split("\n")
        .map(name => name.trim())
        .filter(name => name !== "");
}


function validatePlayers(players) {
    if (players.length < 2) {
        resultArea.textContent = "Du måste ange minst två deltagare.";
        return false;
    }

    const normalizedPlayers = players.map(name => name.toLowerCase());

    if (new Set(normalizedPlayers).size !== players.length) {
        resultArea.textContent = "Deltagarnamn får inte förekomma flera gånger.";
        return false;
    }

    return true;
}


async function sendRequest(url, data) {
    const response = await fetch(url, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    });

    const result = await response.json();

    if (!response.ok) {
        throw new Error(result.error || "Något gick fel.");
    }

    return result;
}


function displayResult(result) {
    currentChallengeId = result.challenge.id;
    currentPlayer = result.player;

    resultArea.textContent =
        `${result.player} får utmaningen: ${result.challenge.text}`;

    skipButton.disabled = false;
}


async function handleGameAction(url, data) {
    resultArea.textContent = "Laddar utmaning...";

    try {
        const result = await sendRequest(url, data);
        displayResult(result);
    } catch (error) {
        resultArea.textContent = `Fel: ${error.message}`;
    }
}


startButton.addEventListener("click", async () => {
    const players = getPlayers();
    const category = categorySelect.value;

    if (!validatePlayers(players)) {
        return;
    }

    currentChallengeId = null;
    currentPlayer = null;
    skipButton.disabled = true;

    await handleGameAction("/api/draw", {
        players: players,
        category: category
    });
});


skipButton.addEventListener("click", async () => {
    const players = getPlayers();
    const category = categorySelect.value;

    if (!validatePlayers(players)) {
        return;
    }

    await handleGameAction("/api/skip", {
        players: players,
        category: category,
        current_player: currentPlayer,
        current_id: currentChallengeId
    });
});

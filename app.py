from flask import Flask, jsonify

app = Flask(__name__)

# Prosty stan startowy cywilizacji Króla Dżdżownic (na start w pamięci)
colony_state = {
    "game": "WORMWORLD",
    "ruler": "Król Dżdżownic",
    "worms": 3,
    "classes": {
        "workers": 2,
        "guards": 1,
        "scouts": 0,
    },
    "depth": 1,
    "threat_level": "low",
}


@app.route("/")
def home():
    return jsonify({"status": "ok", "message": "WORMWORLD server is running!"})


@app.route("/state")
def get_state():
    return jsonify(colony_state)

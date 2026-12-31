from flask import Flask, jsonify, render_template

app = Flask(__name__)

colony_state = {
    "game": "WORMWORLD",
    "ruler": "Król Dżdżownic",
    "worms": 3,
    "classes": {"workers": 2, "guards": 1, "scouts": 0},
    "depth": 1,
    "threat_level": "low",
}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/state")
def get_state():
    return jsonify(colony_state)

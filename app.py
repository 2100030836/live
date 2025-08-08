from flask import Flask, jsonify
from scraper import get_live_scores

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "Welcome to Cricbuzz Live Scores API. Use /live-scores to get match data."})

@app.route("/live-scores")
def live_scores():
    data = get_live_scores()
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)

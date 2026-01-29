from flask import Flask, request, jsonify
from datetime import datetime
from db import collection
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    event = request.headers.get("X-GitHub-Event")
    timestamp = datetime.utcnow()

    # ---------- PUSH EVENT ----------
    if event == "push":
        record = {
            "action": "PUSH",
            "author": data["pusher"]["name"],
            "from_branch": data["ref"].split("/")[-1],
            "to_branch": data["ref"].split("/")[-1],
            "timestamp": timestamp
        }
        collection.insert_one(record)

    # ---------- PULL REQUEST EVENT ----------
    elif event == "pull_request":
        pr = data["pull_request"]
        record = {
            "action": "PULL_REQUEST",
            "author": pr["user"]["login"],
            "from_branch": pr["head"]["ref"],
            "to_branch": pr["base"]["ref"],
            "timestamp": timestamp
        }
        collection.insert_one(record)

    # ---------- MERGE EVENT (Brownie Points) ----------
    elif event == "pull_request" and data["action"] == "closed" and data["pull_request"]["merged"]:
        pr = data["pull_request"]
        record = {
            "action": "MERGE",
            "author": pr["merged_by"]["login"],
            "from_branch": pr["head"]["ref"],
            "to_branch": pr["base"]["ref"],
            "timestamp": timestamp
        }
        collection.insert_one(record)

    return {"status": "ok"}, 200


@app.route("/events", methods=["GET"])
def get_events():
    events = list(collection.find({}, {"_id": 0}).sort("timestamp", -1))
    return jsonify(events)


if __name__ == "__main__":
    app.run(port=5000)

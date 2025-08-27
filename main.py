import os
from flask import Flask, send_file, request, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def index():
    return send_file('src/index.html')

@app.route("/convert", methods=["POST"])
def convert_epoch():
    epoch_time = request.json.get("epoch")
    if epoch_time is None:
        return jsonify({"error": "epoch not provided"}), 400
    try:
        # Convert epoch time to a datetime object
        dt_object = datetime.fromtimestamp(int(epoch_time))
        # Format the datetime object into a human-readable string
        human_readable_time = dt_object.strftime("%A, %B %d, %Y %I:%M:%S %p %Z")
        return jsonify({"human_readable_time": human_readable_time})
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid epoch time"}), 400


def main():
    app.run(port=int(os.environ.get('PORT', 80)))

if __name__ == "__main__":
    main()
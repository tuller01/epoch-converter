import os
from flask import Flask, send_file, request, jsonify
from datetime import datetime, timedelta, timezone

app = Flask(__name__)

@app.route("/")
def index():
    return send_file('src/index.html')

@app.route("/convert", methods=["POST"])
def convert_epoch():
    epoch_time = request.json.get("epoch")
    timezone_offset_minutes = request.json.get("timezoneOffset")

    if epoch_time is None:
        return jsonify({"error": "epoch not provided"}), 400

    try:
        # Convert epoch time to a datetime object in UTC
        dt_utc = datetime.fromtimestamp(int(epoch_time), tz=timezone.utc)
        utc_time_str = dt_utc.strftime("%A, %B %d, %Y %H:%M:%S UTC")

        local_time_str = "Timezone offset not provided"
        if timezone_offset_minutes is not None:
            try:
                # The timezone offset from JS is the difference, in minutes, between UTC and local time.
                # It's positive if the local timezone is behind UTC and negative if it's ahead.
                # So we need to subtract the offset from UTC.
                tz_offset = timedelta(minutes=int(timezone_offset_minutes))
                dt_local = dt_utc - tz_offset
                local_time_str = dt_local.strftime("%A, %B %d, %Y %H:%M:%S")
            except (ValueError, TypeError):
                return jsonify({"error": "Invalid timezone offset"}), 400


        return jsonify({
            "utc_time": utc_time_str,
            "local_time": local_time_str
        })
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid epoch time"}), 400

@app.route("/convert_to_epoch", methods=["POST"])
def convert_to_epoch():
    time_string = request.json.get("timeString")
    timezone_offset_minutes = request.json.get("timezoneOffset")

    if not time_string:
        return jsonify({"error": "timeString not provided"}), 400

    try:
        # Define the expected format of the time string
        # This format is assumed to be in the user's local time
        dt_local = datetime.strptime(time_string, "%Y-%m-%d %H:%M:%S")

        epoch_time = int(dt_local.timestamp())

        return jsonify({"epoch": epoch_time})

    except (ValueError, TypeError):
        return jsonify({"error": "Invalid time string format. Please use YYYY-MM-DD HH:MM:SS"}), 400

def main():
    app.run(port=int(os.environ.get('PORT', 81)))

if __name__ == "__main__":
    main()
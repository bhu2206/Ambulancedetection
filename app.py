from flask import Flask, request, jsonify
from flask_cors import CORS
import time

app = Flask(__name__)
CORS(app)

# Initial state
signals = {
    "north": "green",
    "south": "red",
    "east": "red",
    "west": "red"
}

@app.route('/get_signals', methods=['GET'])
def get_signals():
    return jsonify(signals)

@app.route('/update_signal', methods=['POST'])
def update_signal():
    data = request.get_json()
    direction = data.get("direction")
    ambulance_detected = data.get("ambulance_detected", False)
    global signals

    if ambulance_detected and direction in signals:
        # Turn yellow first (simulate warning)
        for d in signals:
            signals[d] = "yellow"
        time.sleep(1.5)
        # Then turn all red except ambulance direction
        for d in signals:
            signals[d] = "red"
        signals[direction] = "green"
    else:
        # Normal mode (default to north = green)
        for d in signals:
            signals[d] = "red"
        signals["north"] = "green"

    return jsonify({"status": "updated", "signals": signals})

if __name__ == '__main__':
    app.run(debug=True)

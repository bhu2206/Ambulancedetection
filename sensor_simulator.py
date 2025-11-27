import requests
import time
import random

# URL of your backend
backend_url = "http://127.0.0.1:5000/update_signal"

directions = ["north", "south", "east", "west"]

print("🚑 Ambulance Sound Sensor Simulator Started")
print("Press Ctrl + C to stop.\n")

while True:
    # Randomly choose whether an ambulance is detected
    detected = random.choice([True, False])

    if detected:
        direction = random.choice(directions)
        print(f"🔊 Ambulance detected from {direction.upper()} direction!")
        requests.post(backend_url, json={"direction": direction, "ambulance_detected": True})
    else:
        print("No ambulance detected — normal traffic flow.")
        requests.post(backend_url, json={"direction": "north", "ambulance_detected": False})

    time.sleep(5)  # wait 5 seconds before next check

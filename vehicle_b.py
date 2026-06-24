import json

EVENT_FILE = "memory/events.json"

# -----------------------
# Load Events
# -----------------------

with open(EVENT_FILE, "r") as f:
    events = json.load(f)

if len(events) == 0:
    print("No road intelligence available.")
    exit()

# -----------------------
# Latest Hazard
# -----------------------

latest_event = events[-1]

latest_hazard = latest_event["hazard"]

latest_risk = latest_event["risk_score"]

# -----------------------
# Overall Route Analysis
# -----------------------

risk_scores = [e["risk_score"] for e in events]

avg_risk = sum(risk_scores) / len(risk_scores)

high_risk_events = len(
    [r for r in risk_scores if r >= 85]
)

# -----------------------
# Route Prediction
# -----------------------

if avg_risk >= 85 or high_risk_events >= 3:

    route_risk = "HIGH"
    confidence = 90

elif avg_risk >= 75:

    route_risk = "MEDIUM"
    confidence = 80

else:

    route_risk = "LOW"
    confidence = 70

# -----------------------
# Recommendation Engine
# -----------------------

if latest_hazard == "Waterlogging":

    action = "Avoid sudden braking."

elif latest_hazard == "Pothole":

    action = "Reduce speed and maintain lane."

elif latest_hazard == "Sharp Curve":

    action = "Reduce speed before entering curve."

elif latest_hazard == "Speed Breaker":

    action = "Reduce speed below 20 km/h."

else:

    action = "Drive cautiously."

# -----------------------
# Connected Vehicle Alert
# -----------------------

print("\n" + "=" * 60)
print("AUTOCORTEX CONNECTED VEHICLE WARNING")
print("=" * 60)

print(
    f"\nLatest Shared Hazard : {latest_hazard}"
)

print(
    f"Latest Hazard Risk : {latest_risk}"
)

print(
    f"\nPredicted Route Risk : {route_risk}"
)

print(
    f"Confidence : {confidence}%"
)

print(
    f"\nAverage Route Risk Score : {avg_risk:.1f}"
)

print(
    f"High Risk Events : {high_risk_events}"
)

print("\nRecommended Action")

print(action)

print("\nShared Road Intelligence Status")

print("Road memory synchronized successfully.")

print("\n" + "=" * 60)
import json
from collections import Counter

EVENT_FILE = "memory/events.json"

# Load events
with open(EVENT_FILE, "r") as f:
    events = json.load(f)

if len(events) == 0:
    print("No hazard events found.")
    exit()

# Extract data
hazards = [e["hazard"] for e in events]
risk_scores = [e["risk_score"] for e in events]

counter = Counter(hazards)

avg_risk = sum(risk_scores) / len(risk_scores)

high_risk_events = len(
    [r for r in risk_scores if r >= 85]
)

waterlogging_count = counter.get(
    "Waterlogging",
    0
)

pothole_count = counter.get(
    "Pothole",
    0
)

curve_count = counter.get(
    "Sharp Curve",
    0
)

breaker_count = counter.get(
    "Speed Breaker",
    0
)

# -----------------------------
# Route Risk Prediction
# -----------------------------

if avg_risk >= 85 or high_risk_events >= 3:

    route_risk = "HIGH"
    confidence = 90

elif avg_risk >= 75:

    route_risk = "MEDIUM"
    confidence = 80

else:

    route_risk = "LOW"
    confidence = 70

# -----------------------------
# AI Recommendation
# -----------------------------

if waterlogging_count >= 2:

    recommendation = (
        "Avoid route during heavy rainfall."
    )

elif pothole_count >= 2:

    recommendation = (
        "Reduce speed in damaged road segments."
    )

elif curve_count >= 2:

    recommendation = (
        "Enable early steering assistance."
    )

elif breaker_count >= 2:

    recommendation = (
        "Maintain lower speed in urban areas."
    )

else:

    recommendation = (
        "Drive cautiously and monitor hazards."
    )

# -----------------------------
# Report
# -----------------------------

print("\n" + "=" * 60)
print("AUTOCORTEX ROUTE PREDICTION ENGINE")
print("=" * 60)

print(f"\nTotal Events : {len(events)}")

print(f"Average Risk Score : {avg_risk:.1f}")

print(f"High Risk Events : {high_risk_events}")

print(f"\nPredicted Route Risk : {route_risk}")

print(f"Confidence : {confidence}%")

print("\nHazard Breakdown")

for hazard, count in counter.items():

    print(f"{hazard} -> {count}")

print("\nAI Recommendation")

print(recommendation)

print("\n" + "=" * 60)
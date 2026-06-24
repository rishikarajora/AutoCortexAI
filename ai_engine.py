import json
from collections import Counter

EVENT_FILE = "memory/events.json"

with open(EVENT_FILE, "r") as f:
    events = json.load(f)

if len(events) == 0:
    print("No events found")
    exit()

hazards = [e["hazard"] for e in events]

risk_scores = [e["risk_score"] for e in events]

counter = Counter(hazards)

most_common = counter.most_common(1)[0]

avg_risk = sum(risk_scores) / len(risk_scores)

high_risk = len(
    [r for r in risk_scores if r >= 85]
)

print("\n" + "="*50)
print("AUTOCORTEX AI REPORT")
print("="*50)

print(
    f"\nMost Frequent Hazard : {most_common[0]}"
)

print(
    f"Occurrences : {most_common[1]}"
)

print(
    f"\nAverage Risk Score : {avg_risk:.1f}"
)

print(
    f"High Risk Events : {high_risk}"
)

print("\nHazard Distribution")

for hazard,count in counter.items():

    print(
        f"{hazard} -> {count}"
    )

print("\nAI Recommendation")

if most_common[0] == "Waterlogging":

    print(
        "Avoid route during heavy rainfall."
    )

elif most_common[0] == "Pothole":

    print(
        "Reduce speed in damaged road segments."
    )

elif most_common[0] == "Sharp Curve":

    print(
        "Enable early steering assistance."
    )

elif most_common[0] == "Speed Breaker":

    print(
        "Maintain low speed in urban zones."
    )
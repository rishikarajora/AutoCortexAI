import cv2
import os
import json
import random
from datetime import datetime

VIDEO_FOLDER = "data"
ASSETS_FOLDER = "assets"
EVENT_FILE = "memory/events.json"

os.makedirs(ASSETS_FOLDER, exist_ok=True)

# ----------------------------
# Risk Engine
# ----------------------------

RISK_TABLE = {
    "Pothole": (85, 95),
    "Waterlogging": (90, 100),
    "Speed Breaker": (75, 90),
    "Sharp Curve": (70, 85)
}

# ----------------------------
# Recommendation Engine
# ----------------------------

RECOMMENDATIONS = {
    "Pothole": "Reduce speed and maintain lane.",
    "Waterlogging": "Avoid sudden braking.",
    "Speed Breaker": "Reduce speed below 20 km/h.",
    "Sharp Curve": "Reduce speed and stabilize steering."
}

# ----------------------------
# Load Existing Events
# ----------------------------

if os.path.exists(EVENT_FILE):
    try:
        with open(EVENT_FILE, "r") as f:
            events = json.load(f)
    except:
        events = []
else:
    events = []

# ----------------------------
# Load Videos
# ----------------------------

videos = sorted(
    [
        f
        for f in os.listdir(VIDEO_FOLDER)
        if f.endswith(".mp4")
    ]
)

video_index = 0

while video_index < len(videos):

    current_video = videos[video_index]

    video_path = os.path.join(
        VIDEO_FOLDER,
        current_video
    )

    cap = cv2.VideoCapture(video_path)

    frame_no = 0
    selected_hazard = None

    print("\n" + "=" * 50)
    print(f"Playing : {current_video}")
    print("=" * 50)

    print("P -> Pothole")
    print("W -> Waterlogging")
    print("B -> Speed Breaker")
    print("C -> Sharp Curve")
    print("H -> Save Hazard")
    print("N -> Next Video")
    print("Q -> Quit")
    print("=" * 50)

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        frame_no += 1

        cv2.putText(
            frame,
            f"Video : {current_video}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"Frame : {frame_no}",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"Hazard : {selected_hazard}",
            (20, 120),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 0, 255),
            2
        )

        cv2.imshow(
            "AutoCortex v0.3",
            frame
        )

        key = cv2.waitKey(30) & 0xFF

        # ----------------------------
        # Hazard Selection
        # ----------------------------

        if key == ord('p'):
            selected_hazard = "Pothole"
            print("Selected -> Pothole")

        elif key == ord('w'):
            selected_hazard = "Waterlogging"
            print("Selected -> Waterlogging")

        elif key == ord('b'):
            selected_hazard = "Speed Breaker"
            print("Selected -> Speed Breaker")

        elif key == ord('c'):
            selected_hazard = "Sharp Curve"
            print("Selected -> Sharp Curve")

        # ----------------------------
        # Save Hazard
        # ----------------------------

        elif key == ord('h'):

            if selected_hazard is None:
                print("Select hazard first!")
                continue

            risk_score = random.randint(
                RISK_TABLE[selected_hazard][0],
                RISK_TABLE[selected_hazard][1]
            )

            severity = (
                "HIGH"
                if risk_score >= 85
                else "MEDIUM"
            )

            base_video_name = os.path.splitext(
                current_video
            )[0]

            image_name = (
                f"{selected_hazard.replace(' ','')}_"
                f"{base_video_name}_"
                f"{frame_no}.jpg"
            )

            image_path = os.path.join(
                ASSETS_FOLDER,
                image_name
            )

            cv2.imwrite(
                image_path,
                frame
            )

            event = {

                "video": current_video,

                "hazard": selected_hazard,

                "risk_score": risk_score,

                "severity": severity,

                "recommendation":
                RECOMMENDATIONS[selected_hazard],

                "frame": frame_no,

                "timestamp":
                datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),

                "image": image_name
            }

            events.append(event)

            with open(EVENT_FILE, "w") as f:
                json.dump(
                    events,
                    f,
                    indent=4
                )

            print("\nHazard Stored")
            print(event)

        # ----------------------------
        # Next Video
        # ----------------------------

        elif key == ord('n'):
            print(f"Skipping -> {current_video}")
            break

        # ----------------------------
        # Quit
        # ----------------------------

        elif key == ord('q'):

            cap.release()
            cv2.destroyAllWindows()

            with open(EVENT_FILE, "w") as f:
                json.dump(events, f, indent=4)

            exit()

    cap.release()

    video_index += 1

cv2.destroyAllWindows()

with open(EVENT_FILE, "w") as f:
    json.dump(events, f, indent=4)

print("\nSession Finished")
print(f"Total Hazards Stored : {len(events)}")
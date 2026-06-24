import cv2
import json
import random
import os
from datetime import datetime


VIDEO_PATH = "data/road_video.mp4"
EVENT_FILE = "memory/events.json"
ASSETS_DIR = "assets"

os.makedirs(ASSETS_DIR, exist_ok=True)


cap = cv2.VideoCapture(VIDEO_PATH)

frame_no = 0


print("\nControls")
print("H  -> Capture Hazard")
print("Q  -> Quit\n")


while True:

    ret, frame = cap.read()

    if not ret:
        break


    frame_no += 1


    cv2.putText(
        frame,
        f"Frame : {frame_no}",
        (20,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0,255,0),
        2
    )


    cv2.imshow("AutoCortex",frame)


    key = cv2.waitKey(30) & 0xFF



    if key == ord('h'):


        hazard = random.choice([

            "Pothole",
            "Waterlogging",
            "Broken Road",
            "Speed Breaker"

        ])



        risk = random.randint(75,95)



        screenshot_name = f"hazard_{frame_no}.jpg"

        screenshot_path = os.path.join(

            ASSETS_DIR,
            screenshot_name

        )



        cv2.imwrite(

            screenshot_path,
            frame

        )



        event = {


            "hazard":hazard,

            "risk_score":risk,

            "frame":frame_no,

            "time":datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),

            "image":screenshot_name

        }



        try:

            with open(EVENT_FILE,"r") as f:

                data=json.load(f)


        except:

            data=[]



        data.append(event)



        with open(EVENT_FILE,"w") as f:

            json.dump(

                data,
                f,
                indent=4

            )



        print("\nHazard Stored")


        print(event)




    elif key == ord('q'):

        break




cap.release()

cv2.destroyAllWindows()


print("\nAutoCortex Session Ended")
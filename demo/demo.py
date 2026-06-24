import cv2

VIDEO = "../data/road_video.mp4"

cap = cv2.VideoCapture(VIDEO)

total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
fps = cap.get(cv2.CAP_PROP_FPS)

duration = total_frames / fps

print("FPS :", fps)
print("Frames :", total_frames)
print("Duration :", duration)

cap.release()
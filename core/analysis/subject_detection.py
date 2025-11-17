import cv2
import mediapipe as mp

mp_pose = mp.solutions.pose

def detect_subject_center(frame):
    with mp_pose.Pose(static_image_mode=True) as pose:
        results = pose.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        if results.pose_landmarks:
            # nose landmark is a good proxy for body center
            nose = results.pose_landmarks.landmark[mp_pose.PoseLandmark.NOSE]
            h, w, _ = frame.shape
            return int(nose.x * w), int(nose.y * h)
    return None

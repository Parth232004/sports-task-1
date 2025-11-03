import cv2
import mediapipe as mp
import numpy as np

class PoseEstimator:
    def __init__(self):
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose(
            static_image_mode=False,
            model_complexity=1,
            smooth_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        self.mp_drawing = mp.solutions.drawing_utils

    def get_upper_body_joints(self, image):
        """
        Extract upper body joint positions from image
        Returns: dict with shoulder, elbow, wrist coordinates for both arms
        """
        # Convert BGR to RGB
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

        # Process the image
        results = self.pose.process(image_rgb)

        if not results.pose_landmarks:
            return None

        landmarks = results.pose_landmarks.landmark

        # MediaPipe pose landmarks indices for upper body
        joints = {
            'left_shoulder': (landmarks[11].x, landmarks[11].y, landmarks[11].z),
            'right_shoulder': (landmarks[12].x, landmarks[12].y, landmarks[12].z),
            'left_elbow': (landmarks[13].x, landmarks[13].y, landmarks[13].z),
            'right_elbow': (landmarks[14].x, landmarks[14].y, landmarks[14].z),
            'left_wrist': (landmarks[15].x, landmarks[15].y, landmarks[15].z),
            'right_wrist': (landmarks[16].x, landmarks[16].y, landmarks[16].z)
        }

        return joints

    def draw_pose(self, image, joints):
        """
        Draw pose landmarks on image
        """
        # Convert joints back to MediaPipe format for drawing
        if joints:
            # This is a simplified drawing - in practice you'd convert back to landmark format
            pass
        return image
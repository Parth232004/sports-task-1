import numpy as np
import math

class Kinematics:
    @staticmethod
    def calculate_angle(point1, point2, point3):
        """
        Calculate angle at point2 formed by point1-point2-point3
        Points should be tuples/lists of (x, y, z) coordinates
        Returns angle in degrees
        """
        # Convert to numpy arrays
        p1 = np.array(point1)
        p2 = np.array(point2)
        p3 = np.array(point3)

        # Vectors from point2 to point1 and point2 to point3
        v1 = p1 - p2
        v2 = p3 - p2

        # Calculate dot product and magnitudes
        dot_product = np.dot(v1, v2)
        mag_v1 = np.linalg.norm(v1)
        mag_v2 = np.linalg.norm(v2)

        # Avoid division by zero
        if mag_v1 == 0 or mag_v2 == 0:
            return 0

        # Calculate cosine of angle
        cos_angle = dot_product / (mag_v1 * mag_v2)

        # Clamp to avoid numerical errors
        cos_angle = np.clip(cos_angle, -1, 1)

        # Convert to degrees
        angle_rad = math.acos(cos_angle)
        angle_deg = math.degrees(angle_rad)

        return angle_deg

    @staticmethod
    def get_upper_body_angles(joints):
        """
        Calculate key upper body angles from joint positions
        Returns dict with shoulder, elbow angles for both arms
        """
        if not joints:
            return None

        angles = {}

        # Left arm angles
        if all(key in joints for key in ['left_shoulder', 'left_elbow', 'left_wrist']):
            # Elbow angle (shoulder-elbow-wrist)
            angles['left_elbow'] = Kinematics.calculate_angle(
                joints['left_shoulder'],
                joints['left_elbow'],
                joints['left_wrist']
            )

        # Right arm angles
        if all(key in joints for key in ['right_shoulder', 'right_elbow', 'right_wrist']):
            # Elbow angle (shoulder-elbow-wrist)
            angles['right_elbow'] = Kinematics.calculate_angle(
                joints['right_shoulder'],
                joints['right_elbow'],
                joints['right_wrist']
            )

        # Shoulder angles (using simplified calculation - could be enhanced)
        # For now, we'll focus on elbow angles as primary metric

        return angles

    @staticmethod
    def normalize_angles(angles, archetype):
        """
        Normalize angles based on movement archetype
        This could include scaling, offsetting, or other transformations
        """
        # Placeholder for archetype-specific normalization
        # For now, return angles as-is
        return angles
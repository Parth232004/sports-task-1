"""
Sample Video Demo Script for Unified Upper Body Intelligence Engine
Creates a synthetic video demo for testing the movement analysis pipeline
"""

import cv2
import numpy as np
import math
import os

def create_sample_movement_video(output_path='data/sample_movement.mp4', archetype='swimming_freestyle'):
    """
    Create a synthetic video demonstrating movement for testing
    """
    # Video properties
    width, height = 640, 480
    fps = 30
    duration_seconds = 5

    # Create video writer
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

    # Movement parameters based on archetype
    if archetype == 'swimming_freestyle':
        # Simulate freestyle stroke motion
        base_angle = 160
        amplitude = 20
        frequency = 2
    elif archetype == 'pickleball_stroke':
        base_angle = 90
        amplitude = 30
        frequency = 1.5
    elif archetype == 'physio_arm_raise':
        base_angle = 180
        amplitude = 10
        frequency = 0.5
    else:  # cricket_bowling
        base_angle = 60
        amplitude = 15
        frequency = 1

    frames = fps * duration_seconds

    for frame_num in range(frames):
        # Create blank frame
        frame = np.zeros((height, width, 3), dtype=np.uint8)
        frame.fill(50)  # Dark background

        # Calculate current angle in movement cycle
        t = frame_num / fps
        angle_variation = amplitude * math.sin(2 * math.pi * frequency * t)
        current_angle = base_angle + angle_variation

        # Draw simple arm representation
        center_x, center_y = width // 2, height // 2

        # Shoulder
        shoulder = (center_x, center_y - 50)

        # Elbow (calculate position based on angle)
        elbow_length = 80
        elbow_angle_rad = math.radians(90 - current_angle)  # Convert to screen coordinates
        elbow_x = int(shoulder[0] + elbow_length * math.cos(elbow_angle_rad))
        elbow_y = int(shoulder[1] + elbow_length * math.sin(elbow_angle_rad))
        elbow = (elbow_x, elbow_y)

        # Wrist
        wrist_length = 70
        wrist_angle_rad = elbow_angle_rad - math.radians(30)  # Slight bend
        wrist_x = int(elbow[0] + wrist_length * math.cos(wrist_angle_rad))
        wrist_y = int(elbow[1] + wrist_length * math.sin(wrist_angle_rad))
        wrist = (wrist_x, wrist_y)

        # Draw arm segments
        cv2.line(frame, shoulder, elbow, (255, 255, 255), 4)  # Upper arm
        cv2.line(frame, elbow, wrist, (255, 255, 255), 4)    # Forearm

        # Draw joints
        cv2.circle(frame, shoulder, 8, (0, 255, 0), -1)  # Shoulder
        cv2.circle(frame, elbow, 6, (0, 255, 255), -1)   # Elbow
        cv2.circle(frame, wrist, 6, (255, 0, 0), -1)     # Wrist

        # Add text overlay
        cv2.putText(frame, f'{archetype.replace("_", " ").title()}', (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, f'Frame: {frame_num+1}/{frames}', (10, 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
        cv2.putText(frame, f'Angle: {current_angle:.1f}°', (10, 90),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)

        out.write(frame)

    out.release()
    print(f"Sample video created: {output_path}")
    return output_path

if __name__ == "__main__":
    # Create sample videos for all archetypes
    archetypes = ['swimming_freestyle', 'pickleball_stroke', 'physio_arm_raise', 'cricket_bowling']

    for archetype in archetypes:
        output_path = f'data/sample_{archetype}.mp4'
        create_sample_movement_video(output_path, archetype)
        print(f"Created demo video for {archetype}")
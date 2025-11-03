"""
Unified Upper Body Intelligence Engine - Main Pipeline
Detect → Correct → Adjust → Prevent injury in real time
"""

import cv2
import time
import argparse
import sys
import os

# Add current directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from modules.pose_estimator import PoseEstimator
from modules.kinematics import Kinematics
from modules.movement_scorer import MovementScorer
from modules.reference_trajectories import ReferenceTrajectories
from database.database_manager import DatabaseManager
from database.schema import SessionLog, FrameData
from ksml.ksml_tokens import KSMLTokenGenerator, KSMLToken

class UnifiedMovementEngine:
    def __init__(self, archetype='swimming_freestyle', user_id='demo_user'):
        self.archetype = archetype
        self.user_id = user_id

        # Initialize components
        self.pose_estimator = PoseEstimator()
        self.kinematics = Kinematics()
        self.movement_scorer = MovementScorer()
        self.db_manager = DatabaseManager()

        # Session tracking
        self.session_log = SessionLog(user_id, archetype)
        self.frame_count = 0
        self.start_time = time.time()

        # VR and InsightFlow hooks (placeholders)
        self.vr_subscribers = []
        self.insightflow_hooks = []

    def process_frame(self, frame):
        """
        Process a single frame through the complete pipeline
        """
        self.frame_count += 1
        timestamp = time.time() - self.start_time

        # 1. Pose Estimation
        joints = self.pose_estimator.get_upper_body_joints(frame)

        if not joints:
            return None, "No pose detected"

        # 2. Kinematics Calculation
        angles = self.kinematics.get_upper_body_angles(joints)

        if not angles:
            return None, "Could not calculate angles"

        # 3. Movement Scoring
        score_result = self.movement_scorer.score_movement(angles, self.archetype)

        if not score_result:
            return None, "Could not score movement"

        # 4. Generate KSML Tokens
        ksml_tokens = self._generate_ksml_tokens(angles, score_result)

        # 5. Log Frame Data
        frame_data = FrameData(self.frame_count, timestamp)
        frame_data.joints = joints
        frame_data.angles = angles
        frame_data.scores = score_result['joint_scores']
        frame_data.corrections = score_result['corrections']
        frame_data.recommendations = score_result['recommendations']

        self.session_log.frames.append(frame_data)

        # 6. Update Session Score
        self.session_log.overall_score = score_result['overall_score']

        # 7. Trigger VR and InsightFlow hooks
        self._trigger_vr_hooks(score_result, ksml_tokens)
        self._trigger_insightflow_hooks(score_result, ksml_tokens)

        return score_result, ksml_tokens

    def _generate_ksml_tokens(self, angles, score_result):
        """
        Generate KSML tokens for the current frame
        """
        tokens = []

        for joint, angle in angles.items():
            reference = ReferenceTrajectories().get_reference(self.archetype, joint)
            if reference:
                score = score_result['joint_scores'].get(joint, 0)
                correction_tokens = KSMLTokenGenerator.generate_correction_tokens(
                    self.archetype, joint, angle, reference['optimal_range'], score
                )
                tokens.extend(correction_tokens)

        return tokens

    def _trigger_vr_hooks(self, score_result, ksml_tokens):
        """
        Placeholder for VR integration
        """
        # TODO: Send real-time feedback to VR system
        for subscriber in self.vr_subscribers:
            # subscriber.receive_feedback(score_result, ksml_tokens)
            pass

    def _trigger_insightflow_hooks(self, score_result, ksml_tokens):
        """
        Placeholder for InsightFlow integration
        """
        # TODO: Send data to InsightFlow for advanced analytics
        for hook in self.insightflow_hooks:
            # hook.process_movement_data(score_result, ksml_tokens)
            pass

    def end_session(self):
        """
        Finalize and save the movement session
        """
        self.session_log.duration_seconds = time.time() - self.start_time

        # Save to database
        session_id = self.db_manager.save_session(self.session_log)

        # Update user profile
        self.db_manager.update_user_profile(
            self.user_id,
            self.session_log.overall_score,
            self.archetype
        )

        self.db_manager.close()

        return {
            'session_id': session_id,
            'duration': self.session_log.duration_seconds,
            'overall_score': self.session_log.overall_score,
            'frames_processed': len(self.session_log.frames)
        }

    def add_vr_subscriber(self, subscriber):
        """
        Add VR system subscriber
        """
        self.vr_subscribers.append(subscriber)

    def add_insightflow_hook(self, hook):
        """
        Add InsightFlow processing hook
        """
        self.insightflow_hooks.append(hook)

def run_video_demo(video_path=None, archetype='swimming_freestyle'):
    """
    Demo function to run the engine on video or webcam
    """
    engine = UnifiedMovementEngine(archetype=archetype)

    # Open video or webcam
    if video_path:
        cap = cv2.VideoCapture(video_path)
    else:
        cap = cv2.VideoCapture(0)  # Webcam

    if not cap.isOpened():
        print("Error: Could not open video source")
        return

    print(f"Starting {archetype} movement analysis...")
    print("Press 'q' to quit")

    frame_skip = 2  # Process every 2nd frame for performance
    frame_count = 0

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frame_count += 1
        if frame_count % frame_skip != 0:
            continue

        # Process frame
        result, ksml_tokens = engine.process_frame(frame)

        if result:
            # Display results on console
            print(f"\n--- Frame {engine.frame_count} ---")
            print(f"Overall Score: {result['overall_score']:.1f}")
            print(f"Corrections: {', '.join(result['corrections'][:2])}")  # Show first 2
            print(f"Recommendations: {', '.join(result['recommendations'][:2])}")

            # Display KSML tokens
            for token in ksml_tokens[:3]:  # Show first 3 tokens
                print(f"KSML: [{token.token_type.value.upper()}] {token.message}")

        # Show video feed
        cv2.imshow('Movement Analysis', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # End session
    session_summary = engine.end_session()
    print("\n--- Session Summary ---")
    print(f"Duration: {session_summary['duration']:.1f} seconds")
    print(f"Overall Score: {session_summary['overall_score']:.1f}")
    print(f"Frames processed: {session_summary['frames_processed']}")

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Unified Upper Body Intelligence Engine')
    parser.add_argument('--video', type=str, help='Path to video file (optional, uses webcam if not provided)')
    parser.add_argument('--archetype', type=str, default='swimming_freestyle',
                       choices=['swimming_freestyle', 'pickleball_stroke', 'physio_arm_raise', 'cricket_bowling'],
                       help='Movement archetype to analyze')

    args = parser.parse_args()

    run_video_demo(args.video, args.archetype)
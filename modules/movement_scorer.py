import numpy as np
from modules.reference_trajectories import ReferenceTrajectories

class MovementScorer:
    def __init__(self):
        self.reference_trajectories = ReferenceTrajectories()

    def score_movement(self, angles, archetype, time_progression=0.5):
        """
        Score movement quality against reference trajectory
        Returns: dict with scores, corrections, and recommendations
        """
        if not angles or not archetype:
            return None

        scores = {}
        corrections = []
        recommendations = []

        for joint, angle in angles.items():
            reference = self.reference_trajectories.get_reference(archetype, joint)

            if reference:
                # Calculate deviation from optimal range
                optimal_min, optimal_max = reference['optimal_range']
                score = self._calculate_score(angle, optimal_min, optimal_max)
                scores[joint] = score

                # Generate corrections and recommendations
                correction, recommendation = self._generate_feedback(
                    joint, angle, reference, score
                )
                corrections.append(correction)
                recommendations.append(recommendation)

        # Overall score (average of joint scores)
        overall_score = np.mean(list(scores.values())) if scores else 0

        return {
            'overall_score': overall_score,
            'joint_scores': scores,
            'corrections': corrections,
            'recommendations': recommendations,
            'archetype': archetype
        }

    def _calculate_score(self, angle, optimal_min, optimal_max):
        """
        Calculate score based on how close angle is to optimal range
        Returns score from 0-100
        """
        if optimal_min <= angle <= optimal_max:
            return 100  # Perfect score within optimal range

        # Calculate distance to optimal range
        if angle < optimal_min:
            distance = optimal_min - angle
        else:
            distance = angle - optimal_max

        # Score decreases with distance (max penalty at 45 degrees deviation)
        max_deviation = 45
        penalty_factor = min(distance / max_deviation, 1.0)

        return max(0, 100 * (1 - penalty_factor))

    def _generate_feedback(self, joint, angle, reference, score):
        """
        Generate correction text and recommendation based on score
        """
        joint_name = joint.replace('_', ' ').title()
        description = reference['description']

        if score >= 90:
            correction = f"{joint_name} angle is excellent ({angle:.1f}°)"
            recommendation = f"Maintain current {description.lower()}"
        elif score >= 70:
            if angle < reference['optimal_range'][0]:
                correction = f"{joint_name} angle too acute ({angle:.1f}° vs optimal {reference['optimal_range'][0]}-{reference['optimal_range'][1]}°)"
                recommendation = f"Increase {description.lower()}"
            else:
                correction = f"{joint_name} angle too obtuse ({angle:.1f}° vs optimal {reference['optimal_range'][0]}-{reference['optimal_range'][1]}°)"
                recommendation = f"Decrease {description.lower()}"
        else:
            correction = f"{joint_name} angle significantly off ({angle:.1f}° vs optimal {reference['optimal_range'][0]}-{reference['optimal_range'][1]}°)"
            recommendation = f"Focus on proper {description.lower()} technique"

        return correction, recommendation

    def track_improvement(self, session_scores):
        """
        Analyze improvement over multiple sessions
        Returns improvement metrics
        """
        if len(session_scores) < 2:
            return "Need more sessions for improvement analysis"

        scores_over_time = [s['overall_score'] for s in session_scores]
        improvement = scores_over_time[-1] - scores_over_time[0]

        if improvement > 10:
            trend = "Significant improvement"
        elif improvement > 0:
            trend = "Slight improvement"
        elif improvement > -10:
            trend = "Stable performance"
        else:
            trend = "Declining performance"

        return {
            'trend': trend,
            'improvement': improvement,
            'average_score': np.mean(scores_over_time),
            'best_score': max(scores_over_time)
        }
"""
KSML (Knowledge Semantic Movement Language) Token Format Draft v1.0

KSML tokens represent movement decisions, corrections, and semantic understanding
in a structured format that can be processed by AI systems for real-time feedback
and long-term learning.
"""

from enum import Enum
from typing import Dict, List, Any
from datetime import datetime

class KSMLTokenType(Enum):
    CORRECTION = "correction"
    RECOMMENDATION = "recommendation"
    ACHIEVEMENT = "achievement"
    WARNING = "warning"
    INSIGHT = "insight"
    PREDICTION = "prediction"

class KSMLSeverity(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class KSMLToken:
    """
    KSML Token structure for movement intelligence
    """
    def __init__(self,
                 token_type: KSMLTokenType,
                 archetype: str,
                 joint: str,
                 severity: KSMLSeverity,
                 message: str,
                 confidence: float = 1.0,
                 metadata: Dict[str, Any] = None):
        self.token_id = f"ksml_{archetype}_{joint}_{int(datetime.utcnow().timestamp())}"
        self.token_type = token_type
        self.archetype = archetype
        self.joint = joint
        self.severity = severity
        self.message = message
        self.confidence = confidence
        self.timestamp = datetime.utcnow()
        self.metadata = metadata or {}

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'token_type': self.token_type.value,
            'archetype': self.archetype,
            'joint': self.joint,
            'severity': self.severity.value,
            'message': self.message,
            'confidence': self.confidence,
            'timestamp': self.timestamp.isoformat(),
            'metadata': self.metadata
        }

class KSMLTokenGenerator:
    """
    Generates KSML tokens based on movement analysis
    """

    @staticmethod
    def generate_correction_tokens(archetype: str, joint: str, angle: float,
                                 reference_range: tuple, score: float) -> List[KSMLToken]:
        """
        Generate correction tokens for angle deviations
        """
        tokens = []

        if score >= 90:
            tokens.append(KSMLToken(
                token_type=KSMLTokenType.ACHIEVEMENT,
                archetype=archetype,
                joint=joint,
                severity=KSMLSeverity.LOW,
                message=f"Perfect {joint} angle maintained at {angle:.1f}°",
                confidence=score/100,
                metadata={'angle': angle, 'reference_range': reference_range}
            ))
        elif score >= 70:
            tokens.append(KSMLToken(
                token_type=KSMLTokenType.CORRECTION,
                archetype=archetype,
                joint=joint,
                severity=KSMLSeverity.MEDIUM,
                message=f"Adjust {joint} angle from {angle:.1f}° toward {reference_range[0]}-{reference_range[1]}° range",
                confidence=(100-score)/100,
                metadata={'angle': angle, 'reference_range': reference_range, 'deviation': abs(angle - sum(reference_range)/2)}
            ))
        else:
            tokens.append(KSMLToken(
                token_type=KSMLTokenType.WARNING,
                archetype=archetype,
                joint=joint,
                severity=KSMLSeverity.HIGH,
                message=f"Critical {joint} angle correction needed: {angle:.1f}° far from optimal {reference_range[0]}-{reference_range[1]}°",
                confidence=(100-score)/100,
                metadata={'angle': angle, 'reference_range': reference_range, 'deviation': abs(angle - sum(reference_range)/2)}
            ))

        return tokens

    @staticmethod
    def generate_recommendation_tokens(archetype: str, improvement_trend: str) -> List[KSMLToken]:
        """
        Generate recommendation tokens based on performance trends
        """
        tokens = []

        if improvement_trend == "Improving":
            tokens.append(KSMLToken(
                token_type=KSMLTokenType.INSIGHT,
                archetype=archetype,
                joint="overall",
                severity=KSMLSeverity.LOW,
                message=f"Excellent progress in {archetype} technique - continue current practice",
                confidence=0.9,
                metadata={'trend': improvement_trend}
            ))
        elif improvement_trend == "Declining":
            tokens.append(KSMLToken(
                token_type=KSMLTokenType.WARNING,
                archetype=archetype,
                joint="overall",
                severity=KSMLSeverity.HIGH,
                message=f"Performance declining in {archetype} - review technique fundamentals",
                confidence=0.8,
                metadata={'trend': improvement_trend}
            ))

        return tokens

    @staticmethod
    def generate_prediction_tokens(archetype: str, current_score: float,
                                 historical_scores: List[float]) -> List[KSMLToken]:
        """
        Generate prediction tokens for future performance
        """
        tokens = []

        if len(historical_scores) >= 3:
            avg_improvement = (historical_scores[-1] - historical_scores[0]) / len(historical_scores)

            if avg_improvement > 2:
                tokens.append(KSMLToken(
                    token_type=KSMLTokenType.PREDICTION,
                    archetype=archetype,
                    joint="overall",
                    severity=KSMLSeverity.LOW,
                    message=f"Projected continued improvement in {archetype} - maintain consistency",
                    confidence=0.7,
                    metadata={'predicted_improvement': avg_improvement, 'confidence_level': 'high'}
                ))

        return tokens

# Example KSML Token Definitions (10-12 examples as requested)

KSML_EXAMPLES = [
    # 1. Swimming Freestyle Correction
    KSMLToken(
        token_type=KSMLTokenType.CORRECTION,
        archetype="swimming_freestyle",
        joint="left_elbow",
        severity=KSMLSeverity.MEDIUM,
        message="Increase left elbow extension during freestyle pull phase",
        confidence=0.85,
        metadata={'current_angle': 145, 'target_range': (160, 175), 'phase': 'pull'}
    ),

    # 2. Pickleball Achievement
    KSMLToken(
        token_type=KSMLTokenType.ACHIEVEMENT,
        archetype="pickleball_stroke",
        joint="right_elbow",
        severity=KSMLSeverity.LOW,
        message="Perfect racquet swing angle maintained throughout stroke",
        confidence=0.95,
        metadata={'angle': 98, 'optimal_range': (90, 110), 'consistency': 'high'}
    ),

    # 3. Physio Warning
    KSMLToken(
        token_type=KSMLTokenType.WARNING,
        archetype="physio_arm_raise",
        joint="left_elbow",
        severity=KSMLSeverity.HIGH,
        message="Arm not fully extended - risk of incomplete range of motion",
        confidence=0.9,
        metadata={'angle': 155, 'target_range': (170, 180), 'risk_level': 'medium'}
    ),

    # 4. Cricket Bowling Insight
    KSMLToken(
        token_type=KSMLTokenType.INSIGHT,
        archetype="cricket_bowling",
        joint="right_elbow",
        severity=KSMLSeverity.MEDIUM,
        message="Bowling arm angle improving - focus on release timing",
        confidence=0.8,
        metadata={'improvement_rate': 3.2, 'sessions_analyzed': 5}
    ),

    # 5. Swimming Prediction
    KSMLToken(
        token_type=KSMLTokenType.PREDICTION,
        archetype="swimming_freestyle",
        joint="overall",
        severity=KSMLSeverity.LOW,
        message="Projected 15% improvement in freestyle efficiency over next 4 sessions",
        confidence=0.75,
        metadata={'predicted_score': 85, 'timeframe_sessions': 4}
    ),

    # 6. Pickleball Recommendation
    KSMLToken(
        token_type=KSMLTokenType.RECOMMENDATION,
        archetype="pickleball_stroke",
        joint="left_elbow",
        severity=KSMLSeverity.MEDIUM,
        message="Practice controlled swing acceleration to improve consistency",
        confidence=0.7,
        metadata={'focus_area': 'acceleration_control', 'practice_drills': ['shadow_swing', 'slow_motion']}
    ),

    # 7. Physio Achievement
    KSMLToken(
        token_type=KSMLTokenType.ACHIEVEMENT,
        archetype="physio_arm_raise",
        joint="right_elbow",
        severity=KSMLSeverity.LOW,
        message="Full range of motion achieved - excellent rehabilitation progress",
        confidence=0.95,
        metadata={'range_achieved': 175, 'target_range': (170, 180), 'progress_percent': 100}
    ),

    # 8. Cricket Warning
    KSMLToken(
        token_type=KSMLTokenType.WARNING,
        archetype="cricket_bowling",
        joint="left_elbow",
        severity=KSMLSeverity.CRITICAL,
        message="Elbow angle too acute - potential injury risk during delivery stride",
        confidence=0.95,
        metadata={'angle': 35, 'safe_range': (50, 65), 'injury_risk': 'high'}
    ),

    # 9. Swimming Insight
    KSMLToken(
        token_type=KSMLTokenType.INSIGHT,
        archetype="swimming_freestyle",
        joint="overall",
        severity=KSMLSeverity.MEDIUM,
        message="Bilateral symmetry improving - reduce left-side lag in stroke timing",
        confidence=0.8,
        metadata={'symmetry_score': 87, 'left_lag_ms': 120}
    ),

    # 10. Pickleball Prediction
    KSMLToken(
        token_type=KSMLTokenType.PREDICTION,
        archetype="pickleball_stroke",
        joint="right_elbow",
        severity=KSMLSeverity.LOW,
        message="Expected mastery of swing mechanics within 3 practice sessions",
        confidence=0.8,
        metadata={'current_mastery': 78, 'predicted_mastery': 95, 'sessions_to_mastery': 3}
    ),

    # 11. Physio Recommendation
    KSMLToken(
        token_type=KSMLTokenType.RECOMMENDATION,
        archetype="physio_arm_raise",
        joint="overall",
        severity=KSMLSeverity.MEDIUM,
        message="Incorporate daily stretching routine to maintain range of motion",
        confidence=0.85,
        metadata={'recommended_frequency': 'daily', 'duration_minutes': 10}
    ),

    # 12. Cricket Achievement
    KSMLToken(
        token_type=KSMLTokenType.ACHIEVEMENT,
        archetype="cricket_bowling",
        joint="right_elbow",
        severity=KSMLSeverity.LOW,
        message="Consistent bowling arm action - professional-level control achieved",
        confidence=0.9,
        metadata={'consistency_score': 92, 'professional_standard': True}
    )
]
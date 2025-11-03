from datetime import datetime
from typing import List, Dict, Any

# MongoDB Schema Definitions for Unified Upper Body Intelligence Engine

class SessionLog:
    """
    Schema for movement session logs
    """
    def __init__(self, user_id: str, archetype: str, timestamp: datetime = None):
        self.user_id = user_id
        self.archetype = archetype
        self.timestamp = timestamp or datetime.utcnow()
        self.frames = []  # List of FrameData
        self.overall_score = 0.0
        self.duration_seconds = 0.0
        self.metadata = {}

    def to_dict(self):
        return {
            'user_id': self.user_id,
            'archetype': self.archetype,
            'timestamp': self.timestamp,
            'frames': [frame.to_dict() for frame in self.frames],
            'overall_score': self.overall_score,
            'duration_seconds': self.duration_seconds,
            'metadata': self.metadata
        }

class FrameData:
    """
    Schema for individual frame data within a session
    """
    def __init__(self, frame_number: int, timestamp: float):
        self.frame_number = frame_number
        self.timestamp = timestamp
        self.joints = {}  # Dict of joint positions
        self.angles = {}  # Dict of calculated angles
        self.scores = {}  # Dict of joint scores
        self.corrections = []  # List of correction strings
        self.recommendations = []  # List of recommendation strings

    def to_dict(self):
        return {
            'frame_number': self.frame_number,
            'timestamp': self.timestamp,
            'joints': self.joints,
            'angles': self.angles,
            'scores': self.scores,
            'corrections': self.corrections,
            'recommendations': self.recommendations
        }

class UserProfile:
    """
    Schema for user profiles and improvement tracking
    """
    def __init__(self, user_id: str):
        self.user_id = user_id
        self.created_at = datetime.utcnow()
        self.last_session = None
        self.total_sessions = 0
        self.average_scores = {}  # By archetype
        self.improvement_trends = {}  # By archetype
        self.preferences = {}

    def to_dict(self):
        return {
            'user_id': self.user_id,
            'created_at': self.created_at,
            'last_session': self.last_session,
            'total_sessions': self.total_sessions,
            'average_scores': self.average_scores,
            'improvement_trends': self.improvement_trends,
            'preferences': self.preferences
        }

class ArchetypeReference:
    """
    Schema for storing archetype reference data
    """
    def __init__(self, archetype_name: str):
        self.archetype_name = archetype_name
        self.joint_references = {}  # Joint-specific reference data
        self.trajectory_patterns = {}  # Time-based patterns
        self.last_updated = datetime.utcnow()

    def to_dict(self):
        return {
            'archetype_name': self.archetype_name,
            'joint_references': self.joint_references,
            'trajectory_patterns': self.trajectory_patterns,
            'last_updated': self.last_updated
        }

# Collection names for MongoDB
COLLECTIONS = {
    'sessions': 'movement_sessions',
    'users': 'user_profiles',
    'archetypes': 'archetype_references',
    'analytics': 'movement_analytics'
}

# Index definitions for performance
INDEXES = {
    'sessions': [
        ('user_id', 1),
        ('archetype', 1),
        ('timestamp', -1)
    ],
    'users': [
        ('user_id', 1)
    ],
    'archetypes': [
        ('archetype_name', 1)
    ]
}
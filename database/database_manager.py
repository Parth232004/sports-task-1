import os
from pymongo import MongoClient
from datetime import datetime
from database.schema import SessionLog, FrameData, UserProfile, ArchetypeReference

class DatabaseManager:
    def __init__(self):
        # MongoDB Atlas connection string (should be in environment variables)
        self.connection_string = os.getenv('MONGODB_ATLAS_URI',
                                         'mongodb://localhost:27017/sports_intelligence')

        try:
            self.client = MongoClient(self.connection_string)
            self.db = self.client['sports_intelligence']
            print("Connected to MongoDB successfully")
        except Exception as e:
            print(f"Failed to connect to MongoDB: {e}")
            self.client = None
            self.db = None

    def save_session(self, session_log: SessionLog):
        """
        Save a complete movement session to database
        """
        if self.db is None:
            print("Database not connected - session not saved")
            return None

        try:
            result = self.db.sessions.insert_one(session_log.to_dict())
            print(f"Session saved with ID: {result.inserted_id}")
            return result.inserted_id
        except Exception as e:
            print(f"Error saving session: {e}")
            return None

    def get_user_sessions(self, user_id: str, archetype: str = None, limit: int = 10):
        """
        Retrieve user's movement sessions
        """
        if self.db is None:
            return []

        query = {'user_id': user_id}
        if archetype:
            query['archetype'] = archetype

        try:
            sessions = list(self.db.sessions.find(query)
                          .sort('timestamp', -1)
                          .limit(limit))
            return sessions
        except Exception as e:
            print(f"Error retrieving sessions: {e}")
            return []

    def update_user_profile(self, user_id: str, session_score: float, archetype: str):
        """
        Update user profile with latest session data
        """
        if self.db is None:
            return

        try:
            # Get existing profile or create new one
            profile = self.db.users.find_one({'user_id': user_id})
            if not profile:
                profile = UserProfile(user_id).to_dict()

            # Update statistics
            profile['last_session'] = datetime.utcnow()
            profile['total_sessions'] = profile.get('total_sessions', 0) + 1

            # Update average scores by archetype
            if 'average_scores' not in profile:
                profile['average_scores'] = {}

            current_avg = profile['average_scores'].get(archetype, 0)
            session_count = profile.get(f'{archetype}_count', 0) + 1
            new_avg = (current_avg * (session_count - 1) + session_score) / session_count

            profile['average_scores'][archetype] = new_avg
            profile[f'{archetype}_count'] = session_count

            # Upsert the profile
            self.db.users.replace_one(
                {'user_id': user_id},
                profile,
                upsert=True
            )

        except Exception as e:
            print(f"Error updating user profile: {e}")

    def get_user_analytics(self, user_id: str):
        """
        Get comprehensive analytics for a user
        """
        if self.db is None:
            return None

        try:
            profile = self.db.users.find_one({'user_id': user_id})
            sessions = self.get_user_sessions(user_id, limit=50)

            if not profile:
                return None

            analytics = {
                'user_id': user_id,
                'total_sessions': profile.get('total_sessions', 0),
                'average_scores': profile.get('average_scores', {}),
                'last_session': profile.get('last_session'),
                'recent_sessions': sessions[:5],  # Last 5 sessions
                'improvement_trends': self._calculate_trends(sessions)
            }

            return analytics

        except Exception as e:
            print(f"Error getting user analytics: {e}")
            return None

    def _calculate_trends(self, sessions):
        """
        Calculate improvement trends from session data
        """
        if len(sessions) < 2:
            return "Insufficient data for trend analysis"

        scores_by_archetype = {}
        for session in sessions:
            arch = session.get('archetype', 'unknown')
            score = session.get('overall_score', 0)
            if arch not in scores_by_archetype:
                scores_by_archetype[arch] = []
            scores_by_archetype[arch].append(score)

        trends = {}
        for arch, scores in scores_by_archetype.items():
            if len(scores) >= 2:
                improvement = scores[-1] - scores[0]
                if improvement > 5:
                    trends[arch] = "Improving"
                elif improvement < -5:
                    trends[arch] = "Declining"
                else:
                    trends[arch] = "Stable"

        return trends

    def close(self):
        """
        Close database connection
        """
        if self.client:
            self.client.close()
            print("Database connection closed")
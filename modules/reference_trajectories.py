import numpy as np

class ReferenceTrajectories:
    """
    Defines gold standard reference trajectories for different movement archetypes
    """

    # Reference angle ranges and patterns for each archetype
    REFERENCES = {
        'swimming_freestyle': {
            'left_elbow': {
                'min_angle': 150,  # degrees
                'max_angle': 180,
                'optimal_range': (160, 175),
                'description': 'Arm extension during freestyle stroke'
            },
            'right_elbow': {
                'min_angle': 150,
                'max_angle': 180,
                'optimal_range': (160, 175),
                'description': 'Arm extension during freestyle stroke'
            }
        },

        'pickleball_stroke': {
            'left_elbow': {
                'min_angle': 80,
                'max_angle': 120,
                'optimal_range': (90, 110),
                'description': 'Racquet swing angle'
            },
            'right_elbow': {
                'min_angle': 80,
                'max_angle': 120,
                'optimal_range': (90, 110),
                'description': 'Racquet swing angle'
            }
        },

        'physio_arm_raise': {
            'left_elbow': {
                'min_angle': 160,
                'max_angle': 180,
                'optimal_range': (170, 180),
                'description': 'Straight arm during raise'
            },
            'right_elbow': {
                'min_angle': 160,
                'max_angle': 180,
                'optimal_range': (170, 180),
                'description': 'Straight arm during raise'
            }
        },

        'cricket_bowling': {
            'left_elbow': {
                'min_angle': 40,
                'max_angle': 70,
                'optimal_range': (50, 65),
                'description': 'Bowling arm angle at release'
            },
            'right_elbow': {
                'min_angle': 40,
                'max_angle': 70,
                'optimal_range': (50, 65),
                'description': 'Bowling arm angle at release'
            }
        }
    }

    @staticmethod
    def get_reference(archetype, joint):
        """
        Get reference data for specific archetype and joint
        """
        if archetype not in ReferenceTrajectories.REFERENCES:
            return None

        if joint not in ReferenceTrajectories.REFERENCES[archetype]:
            return None

        return ReferenceTrajectories.REFERENCES[archetype][joint]

    @staticmethod
    def get_all_archetypes():
        """
        Return list of all supported archetypes
        """
        return list(ReferenceTrajectories.REFERENCES.keys())

    @staticmethod
    def get_trajectory_pattern(archetype):
        """
        Get the expected angle trajectory pattern over time for an archetype
        Returns a function that takes time (0-1) and returns expected angle
        """
        patterns = {
            'swimming_freestyle': lambda t: 170 - 20 * np.sin(2 * np.pi * t),  # Oscillating pattern
            'pickleball_stroke': lambda t: 90 + 30 * np.sin(np.pi * t),  # Quick swing
            'physio_arm_raise': lambda t: 180 - 10 * t,  # Gradual straightening
            'cricket_bowling': lambda t: 60 - 20 * t + 10 * np.sin(4 * np.pi * t)  # Complex bowling motion
        }

        return patterns.get(archetype, lambda t: 90)  # Default constant angle
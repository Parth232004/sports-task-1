# Unified Upper Body Intelligence Engine

## Overview
This is a Sovereign AI movement engine that understands upper-body biomechanics across 4 archetypes:
- Swimming Freestyle
- Pickleball Stroke
- Generic Physio Arm Raise / Stretch
- Cricket Bowling Arm Path

**Mission**: Detect → Correct → Adjust → Prevent injury in real time. This unified model works on camera → video input (mobile/laptop/multi-cam) and will eventually power sports excellence, physiotherapy, robotic prosthetics, and biomechanical healing.

**Deadline**: 9 November 2025
**Submission**: Vinayak (Task Bank) only

## Architecture

### Core Components
- **Pose Estimation** (`modules/pose_estimator.py`): MediaPipe-based joint detection for upper body (shoulder, elbow, wrist)
- **Kinematics** (`modules/kinematics.py`): Angle calculations between joints using 3D vector math
- **Reference Trajectories** (`modules/reference_trajectories.py`): Gold standard movement patterns for 4 archetypes
- **Movement Scoring** (`modules/movement_scorer.py`): Real-time quality assessment vs reference ranges
- **Database Layer** (`database/`): MongoDB Atlas integration for session logging and user profiles
- **KSML Tokens** (`ksml/ksml_tokens.py`): Semantic movement language for AI processing and decisions

### Pipeline Flow
1. **Input**: Video/camera feed (supports webcam, video files, multi-camera)
2. **Detection**: Upper body joint positions (shoulder, elbow, wrist) via MediaPipe
3. **Analysis**: Calculate joint angles using kinematics (shoulder-elbow-wrist angles)
4. **Scoring**: Compare against archetype-specific reference patterns (0-100 score)
5. **Feedback**: Generate corrections, recommendations, and KSML semantic tokens
6. **Logging**: Store session data, frame-by-frame angles, scores in MongoDB Atlas
7. **Output**: Real-time console feedback + structured KSML tokens for AI processing

### Integration Points
- **VR Ready**: Modular hooks for Yaseen's VR system (`add_vr_subscriber()`)
- **InsightFlow Ready**: Placeholder hooks for advanced analytics (`add_insightflow_hook()`)
- **Future RL**: Pipeline designed for reinforcement learning adaptive difficulty

## Installation & Setup

### Prerequisites
- Python 3.8+
- MongoDB Atlas account (optional - falls back to local MongoDB)

### Quick Start
```bash
# Install dependencies
pip install -r requirements.txt

# Set MongoDB Atlas connection (optional)
export MONGODB_ATLAS_URI="your-mongodb-atlas-connection-string"

# Run webcam demo
python src/main_pipeline.py --archetype swimming_freestyle

# Run with video file
python src/main_pipeline.py --video path/to/video.mp4 --archetype pickleball_stroke
```

## Usage

### Demo with Webcam
```bash
python src/main_pipeline.py --archetype swimming_freestyle
```

### Demo with Video File
```bash
python src/main_pipeline.py --video path/to/video.mp4 --archetype pickleball_stroke
```

### Supported Archetypes
- `swimming_freestyle`
- `pickleball_stroke`
- `physio_arm_raise`
- `cricket_bowling`

## KSML Token Format

KSML (Knowledge Semantic Movement Language) provides structured semantic tokens for movement intelligence:

### Token Types
- **CORRECTION**: Specific angle/form adjustments needed
- **RECOMMENDATION**: General technique improvement suggestions
- **ACHIEVEMENT**: Recognition of excellent form
- **WARNING**: Potential injury risks or significant deviations
- **INSIGHT**: Pattern recognition and trend analysis
- **PREDICTION**: Future performance forecasting

### Example Token
```json
{
  "token_id": "ksml_swimming_freestyle_left_elbow_1730745600",
  "token_type": "correction",
  "archetype": "swimming_freestyle",
  "joint": "left_elbow",
  "severity": "medium",
  "message": "Increase left elbow extension during freestyle pull phase",
  "confidence": 0.85,
  "timestamp": "2025-11-03T09:33:40.006Z",
  "metadata": {
    "current_angle": 145,
    "target_range": [160, 175],
    "phase": "pull"
  }
}
```

## Database Schema

### Collections
- **sessions**: Movement session logs with frame-by-frame data
- **users**: User profiles and improvement tracking
- **archetypes**: Reference movement patterns

### Key Metrics Tracked
- Joint angles per frame
- Movement scores vs reference trajectories
- Session duration and frame count
- Improvement trends over time
- Archetype-specific performance analytics

## Integration Points

### VR Integration (Future)
- Modular hooks in `UnifiedMovementEngine.add_vr_subscriber()`
- Real-time feedback streaming to VR environments

### InsightFlow Integration (Future)
- Advanced analytics processing hooks
- Machine learning model training data pipeline

## Development

### Project Structure
```
sports-task-1/
├── src/
│   └── main_pipeline.py          # Main execution pipeline
├── modules/
│   ├── pose_estimator.py         # Joint detection
│   ├── kinematics.py             # Angle calculations
│   ├── reference_trajectories.py # Gold standards
│   └── movement_scorer.py        # Quality assessment
├── database/
│   ├── schema.py                 # Data models
│   └── database_manager.py       # MongoDB interface
├── ksml/
│   └── ksml_tokens.py            # Semantic tokens
├── config/
├── data/
├── requirements.txt
└── README.md
```

### Adding New Archetypes
1. Define reference ranges in `ReferenceTrajectories.REFERENCES`
2. Add trajectory pattern function
3. Update command-line argument choices
4. Test with sample movements

## Performance & Technical Notes
- **Real-time Processing**: Analyzes every 2nd frame for optimal performance
- **Modular Architecture**: Components can be distributed across systems
- **Database Async**: Operations designed for non-blocking performance
- **Multi-Platform**: Works on mobile, laptop, and multi-camera setups
- **VR-Ready**: Hooks prepared for real-time VR feedback integration

## Future Roadmap (Post-Nov 9)
- **RL Integration**: Reinforcement learning for adaptive difficulty adjustment
- **Multi-Camera**: 3D pose estimation with multiple camera inputs
- **Injury Prediction**: Advanced ML models for injury risk assessment
- **Professional Integration**: Connect with coaching systems and biomechanical analysis tools
- **VR Deployment**: Full integration with Yaseen's VR movement training system
- **InsightFlow Analytics**: Advanced performance analytics and trend prediction

## Learning Outcomes
This project takes you from beginner → intermediate in:
- Computer vision and pose estimation (MediaPipe/OpenPose)
- Biomechanical kinematics and angle calculations
- Python/Node.js pipeline development
- MongoDB Atlas database design and integration
- Real-time AI feedback systems
- Semantic token architectures (KSML)

## License & Submission
**Deadline**: 9 November 2025
**Submission Path**: Vinayak (Task Bank) only
[Internal project - no public license]
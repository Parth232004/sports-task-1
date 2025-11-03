# Unified Upper Body Intelligence Engine

## Overview
This is a Sovereign AI movement engine that understands upper-body biomechanics across 4 archetypes:
- Swimming Freestyle
- Pickleball Stroke
- Generic Physio Arm Raise / Stretch
- Cricket Bowling Arm Path

The engine provides real-time detection, correction, adjustment, and injury prevention through computer vision and AI.

## Architecture

### Core Components
- **Pose Estimation** (`modules/pose_estimator.py`): MediaPipe-based joint detection
- **Kinematics** (`modules/kinematics.py`): Angle calculations between joints
- **Reference Trajectories** (`modules/reference_trajectories.py`): Gold standard movement patterns
- **Movement Scoring** (`modules/movement_scorer.py`): Real-time quality assessment
- **Database Layer** (`database/`): MongoDB Atlas integration for session logging
- **KSML Tokens** (`ksml/ksml_tokens.py`): Semantic movement language for AI processing

### Pipeline Flow
1. **Input**: Video/camera feed
2. **Detection**: Upper body joint positions (shoulder, elbow, wrist)
3. **Analysis**: Calculate joint angles and movement trajectories
4. **Scoring**: Compare against archetype-specific reference patterns
5. **Feedback**: Generate corrections and recommendations
6. **Logging**: Store session data in MongoDB
7. **Output**: Real-time console feedback + KSML tokens

## Installation

### Prerequisites
- Python 3.8+
- MongoDB Atlas account (optional, falls back to local MongoDB)

### Setup
```bash
# Clone repository
git clone <repository-url>
cd sports-task-1

# Install dependencies
pip install -r requirements.txt

# Set MongoDB connection (optional)
export MONGODB_ATLAS_URI="your-mongodb-atlas-connection-string"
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

## Performance Considerations
- Processes every 2nd frame for real-time performance
- Modular design allows for distributed processing
- Database operations are asynchronous where possible

## Future Enhancements
- RL-based adaptive difficulty adjustment
- Multi-camera support for 3D pose estimation
- Advanced injury prediction models
- Integration with professional coaching systems

## License
[Add appropriate license information]

## Contributing
[Add contribution guidelines]
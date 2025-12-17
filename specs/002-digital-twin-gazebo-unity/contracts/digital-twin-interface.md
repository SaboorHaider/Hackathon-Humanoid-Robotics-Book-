# Digital Twin Interface Contract

## Overview
This contract defines the conceptual interface between Gazebo physics simulation, Unity visualization, and sensor simulation environments for the digital twin implementation.

## Core Interface: Simulation Synchronization

### Data Exchange Protocol
```
Gazebo Physics → Unity Visualization
- Robot pose (position, orientation)
- Joint states (angles, velocities)
- Physics state (collisions, forces)

Unity Visualization → Gazebo Physics
- User interactions (clicks, commands)
- Environmental changes (lighting, obstacles)

Gazebo Sensors → Data Consumers
- LiDAR: sensor_msgs/LaserScan
- Depth Camera: sensor_msgs/Image (depth)
- IMU: sensor_msgs/Imu
```

### Message Format Specifications

#### Robot Pose Message
```json
{
  "timestamp": "ISO8601",
  "robot_id": "string",
  "position": {
    "x": "float64",
    "y": "float64",
    "z": "float64"
  },
  "orientation": {
    "qx": "float64",
    "qy": "float64",
    "qz": "float64",
    "qw": "float64"
  }
}
```

#### Joint States Message
```json
{
  "timestamp": "ISO8601",
  "robot_id": "string",
  "joint_names": ["string"],
  "positions": ["float64"],
  "velocities": ["float64"],
  "effort": ["float64"]
}
```

#### Sensor Data Message
```json
{
  "timestamp": "ISO8601",
  "sensor_id": "string",
  "sensor_type": "lidar|camera|imu",
  "data": "sensor-specific payload",
  "frame_id": "string"
}
```

## Quality of Service Requirements

### Timing Requirements
- **Pose synchronization**: < 50ms latency between physics and visualization
- **Sensor data update**: 30Hz minimum for visual sensors, 100Hz for IMU
- **Command response**: < 100ms from Unity input to Gazebo physics update

### Accuracy Requirements
- **Position accuracy**: < 1cm difference between Gazebo and Unity
- **Timing synchronization**: < 10ms difference between simulation clocks
- **Sensor fidelity**: Simulated sensors must match real sensor characteristics within 5%

## Error Handling Contract

### Failure Modes
1. **Physics-Visualization desync**
   - Detection: Position difference > 5cm for > 1 second
   - Recovery: Resynchronize from physics state

2. **Sensor data loss**
   - Detection: No sensor data for > 2 seconds
   - Recovery: Log error, continue with last known state

3. **Communication failure**
   - Detection: No communication for > 5 seconds
   - Recovery: Pause simulation, attempt reconnection

## Validation Criteria

### Functional Validation
- [ ] Robot movements are synchronized between Gazebo and Unity
- [ ] Sensor data reflects the same environmental state
- [ ] User interactions in Unity affect Gazebo simulation
- [ ] Physics in Gazebo affects Unity visualization

### Performance Validation
- [ ] Frame rate maintained above 30 FPS in Unity
- [ ] Physics simulation runs at real-time speed
- [ ] Sensor data updates occur at specified rates
- [ ] Memory usage remains stable during extended runs

## Compatibility Requirements

### Gazebo Compatibility
- Gazebo Classic 11.x or Gazebo Garden
- ROS 2 Humble Hawksbill or later
- Compatible with URDF robot descriptions

### Unity Compatibility
- Unity 2022.3 LTS or later
- Compatible with ROS# or Unity Robotics packages
- Supports standard 3D model formats (FBX, OBJ, glTF)

### Hardware Requirements
- Multi-core processor (4+ cores recommended)
- 8GB+ RAM (16GB recommended for complex scenes)
- Dedicated GPU with OpenGL 4.3+ support
# Data Model: Module 2: The Digital Twin (Gazebo & Unity)

## Overview
This document describes the key entities and their relationships for the digital twin simulation module. Since this is primarily a documentation module with educational content, the "data model" focuses on the conceptual entities and their relationships that students will learn about.

## Entity: Gazebo Simulation Environment
**Description**: Physics-based simulation space with realistic gravity, collisions, and environmental properties
**Attributes**:
- Environment configuration (gravity, friction, restitution)
- Physics engine parameters (ODE, Bullet, or DART settings)
- World model (terrain, obstacles, lighting)
- Simulation time parameters

**Relationships**:
- Contains multiple Humanoid Robot Models
- Supports multiple Simulated Sensors
- Defines Environmental Properties

## Entity: Unity Visualization Environment
**Description**: High-fidelity rendering environment for visual representation and HRI scenarios
**Attributes**:
- Rendering settings (quality, lighting, shadows)
- Material properties (textures, shaders, PBR materials)
- Camera configurations (FOV, position, rendering path)
- Scene hierarchy and transforms

**Relationships**:
- Contains multiple Humanoid Robot Models (visual representation)
- Supports Human-Robot Interaction scenarios
- Integrates with external data sources for visualization

## Entity: Simulated Sensors
**Description**: Virtual sensor implementations (LiDAR, Depth Cameras, IMUs) that generate realistic sensor data
**Subtypes**:
1. **LiDAR Sensor**
   - Attributes: Range, resolution, field of view, update rate
   - Output: Point cloud data
2. **Depth Camera**
   - Attributes: Resolution, focal length, depth range, noise parameters
   - Output: Depth images and RGB data
3. **IMU Sensor**
   - Attributes: Acceleration noise, gyroscope noise, orientation accuracy
   - Output: Acceleration, angular velocity, orientation data

**Relationships**:
- Attached to Humanoid Robot Models
- Generate Sensor Data streams
- Configured within Simulation Environments

## Entity: Humanoid Robot Model
**Description**: 3D model with physical properties, joints, and sensors for simulation
**Attributes**:
- Physical properties (mass, dimensions, center of mass)
- Joint configurations (DOF, limits, actuator properties)
- Link properties (inertia, collision geometry)
- URDF/SDF definition
- Visual mesh references

**Relationships**:
- Exists in both Gazebo and Unity environments
- Contains multiple Simulated Sensors
- Participates in Physics Simulation
- Supports Human-Robot Interaction scenarios

## Entity: Documentation Module
**Description**: Educational content in Markdown format covering the digital twin concepts
**Attributes**:
- Content structure (chapters, sections, subsections)
- Learning objectives
- Prerequisites and requirements
- Code examples and snippets
- Diagrams and illustrations
- References and citations

**Relationships**:
- Covers all three simulation aspects (Gazebo, Unity, Sensors)
- References authoritative sources
- Provides practical examples

## Entity: Simulation Configuration
**Description**: Configuration files and parameters that define simulation behavior
**Attributes**:
- Environment parameters (gravity, friction, etc.)
- Robot parameters (mass, dimensions, etc.)
- Sensor parameters (resolution, noise, etc.)
- Integration parameters (ROS 2 topics, message types)

**Relationships**:
- Links to specific Simulation Environments
- Configures specific Robot Models
- Defines Sensor placements and properties

## State Transitions

### Humanoid Robot Model States
- **Idle**: Robot is stationary with no active control
- **Simulated**: Robot is running physics simulation
- **Controlled**: Robot is receiving commands and moving
- **Paused**: Simulation is temporarily stopped

### Simulation Environment States
- **Configuration**: Environment is being set up
- **Running**: Physics simulation is active
- **Paused**: Simulation is temporarily stopped
- **Recording**: Data is being captured
- **Replaying**: Previous simulation data is being played back

## Validation Rules
1. **Physics Consistency**: All physical properties must be positive values
2. **Sensor Range**: Sensor parameters must be within realistic ranges
3. **Joint Limits**: Joint configurations must respect physical constraints
4. **Documentation Completeness**: All content must meet word count requirements (3000-5000 words)
5. **Source Attribution**: All information must reference authoritative sources
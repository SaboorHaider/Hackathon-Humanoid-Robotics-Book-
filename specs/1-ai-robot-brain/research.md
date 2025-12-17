# Research: AI-Robot Brain (NVIDIA Isaac™)

**Feature**: 1-ai-robot-brain
**Created**: 2025-12-17
**Status**: Completed
**Plan Reference**: [specs/1-ai-robot-brain/plan.md](../specs/1-ai-robot-brain/plan.md)

## Research Summary

This research document resolves the unknowns identified in the technical context of the AI-Robot Brain implementation plan.

## Technology Decisions

### Language/Version
- **Decision**: Python 3.8+ for ROS 2 nodes and Isaac ROS packages
- **Rationale**: ROS 2 Humble Hawksbill officially supports Python 3.8+ on Ubuntu 20.04/22.04 LTS. This ensures compatibility with NVIDIA Isaac ROS packages and provides access to extensive robotics libraries.
- **Alternatives considered**:
  - Python 3.10/3.11: Would require additional dependency management
  - C++ only: Would reduce accessibility for educational purposes

### Storage
- **Decision**: No persistent storage required beyond ROS message passing and parameter server
- **Rationale**: The AI-Robot Brain module primarily operates with real-time sensor data, maps, and navigation plans that are handled through ROS topics, services, and actions. Simulation data can be exported to files as needed but doesn't require a dedicated database.
- **Alternatives considered**:
  - SQLite: For storing simulation results (rejected - overkill for use case)
  - PostgreSQL: For complex data persistence (rejected - not needed for robotics application)

### Testing
- **Decision**: Combination of ROS 2 testing frameworks including rostest, pytest, and custom simulation validation scripts
- **Rationale**: ROS 2 ecosystem provides comprehensive testing tools specifically designed for robotics applications. This includes unit testing with pytest, integration testing with rostest, and simulation-based validation for navigation algorithms.
- **Alternatives considered**:
  - Pure pytest: Insufficient for ROS-specific testing needs
  - Custom testing framework: Would require significant development effort

### Performance Goals
- **Decision**:
  - Real-time simulation at 30+ FPS for basic scenarios
  - VSLAM processing at 10+ Hz for reliable mapping
  - Path planning under 2 seconds for typical indoor environments (up to 50x50m)
- **Rationale**: These performance targets align with standard robotics applications and educational requirements. 10Hz VSLAM provides sufficient update rate for navigation, while 30FPS simulation enables realistic training scenarios.
- **Alternatives considered**:
  - Higher FPS: Would require more computational resources
  - Lower Hz: Would reduce navigation reliability

### Constraints
- **Decision**:
  - NVIDIA GPU with CUDA 11.8+ (minimum RTX 2060 or equivalent)
  - 16GB RAM for simulation workloads
  - 5cm localization accuracy in controlled indoor environments
- **Rationale**: These specifications ensure compatibility with NVIDIA Isaac Sim and Isaac ROS packages while providing realistic performance expectations for educational users.
- **Alternatives considered**:
  - Lower spec requirements: Would limit simulation fidelity
  - Higher accuracy targets: Would require more complex algorithms and tuning

## Implementation Recommendations

Based on this research, the implementation should:

1. Use ROS 2 Humble Hawksbill with Python 3.8+ as the primary development environment
2. Leverage Isaac ROS packages for perception and navigation
3. Implement simulation scenarios that can run at 30+ FPS on recommended hardware
4. Design VSLAM algorithms to operate at 10+ Hz for reliable performance
5. Create educational examples that demonstrate path planning within the 2-second constraint
# Quickstart Guide: AI-Robot Brain (NVIDIA Isaac™)

**Feature**: 1-ai-robot-brain
**Created**: 2025-12-17
**Status**: Draft
**Target Audience**: Students and developers in Physical AI & Humanoid Robotics

## Prerequisites

- Ubuntu 20.04 or 22.04 LTS
- NVIDIA GPU with CUDA 11.8+ support (minimum RTX 2060)
- 16GB+ RAM
- ROS 2 Humble Hawksbill installed
- NVIDIA Isaac Sim and Isaac ROS packages

## Setup Steps

### 1. Install Dependencies

```bash
# Install ROS 2 Humble
sudo apt update
sudo apt install ros-humble-desktop python3-rosdep2 python3-colcon-common-extensions

# Install NVIDIA Isaac Sim (follow official installation guide)
# Download from NVIDIA Developer portal

# Install Isaac ROS packages
sudo apt install ros-humble-isaac-ros-common ros-humble-isaac-ros-gems
```

### 2. Create Workspace

```bash
mkdir -p ~/isaac_ros_ws/src
cd ~/isaac_ros_ws
colcon build
source install/setup.bash
```

### 3. Clone Required Packages

```bash
cd ~/isaac_ros_ws/src
git clone https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_vslam.git
git clone https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_bipedal_controller.git
git clone https://github.com/ros-planning/navigation2.git -b humble
```

### 4. Build the Workspace

```bash
cd ~/isaac_ros_ws
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
source install/setup.bash
```

## Basic Usage

### 1. Launch Simulation Environment

```bash
# Launch Isaac Sim with a basic humanoid robot
ros2 launch isaac_sim_examples humanoid_simulation.launch.py
```

### 2. Run VSLAM Algorithm

```bash
# Launch VSLAM node for localization and mapping
ros2 launch isaac_ros_vslam vslam_humanoid.launch.py
```

### 3. Execute Path Planning

```bash
# Launch Nav2 with bipedal-specific controllers
ros2 launch nav2_bipedal bringup_launch.py
```

## Example: Simple Navigation Task

1. Launch the simulation environment with a humanoid robot
2. Set an initial pose for the robot in the environment
3. Use RViz to set a navigation goal
4. Monitor the VSLAM output and path planning results
5. Observe the robot's bipedal locomotion as it navigates

## Troubleshooting

- **Simulation performance issues**: Ensure GPU meets minimum requirements and drivers are up to date
- **VSLAM tracking failure**: Check lighting conditions and ensure sufficient visual features in environment
- **Path planning errors**: Verify robot kinematic constraints are properly configured

## Next Steps

- Explore the tutorial examples in the documentation
- Experiment with different humanoid robot models
- Customize simulation environments for specific scenarios
- Implement custom perception algorithms using Isaac ROS
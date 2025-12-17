# Quickstart Guide: Module 2 - The Digital Twin (Gazebo & Unity)

## Overview
This quickstart guide provides a fast path to getting started with Gazebo and Unity simulation for humanoid robotics. This guide covers the essential setup and basic examples to help you understand digital twin concepts.

## Prerequisites
- Basic understanding of robotics concepts
- Familiarity with command line tools
- Access to a computer capable of running simulation software

## Setup Requirements

### Gazebo Environment
1. Install ROS 2 (Humble Hawksbill or later recommended)
2. Install Gazebo (Classic or Garden)
3. Install required dependencies:
   ```bash
   sudo apt-get install ros-humble-gazebo-ros-pkgs ros-humble-gazebo-plugins
   ```

### Unity Environment
1. Download and install Unity Hub
2. Install Unity LTS version (2022.3.x or later)
3. Install Unity Robotics packages via Package Manager
4. Optional: Install ROS# for Unity for ROS 2 integration

## Basic Gazebo Simulation Setup

### 1. Launch Gazebo with a basic world
```bash
# Launch Gazebo with an empty world
gz sim -r -v 1 empty.sdf
```

### 2. Create a simple humanoid model
Create a basic humanoid model in URDF format:
```xml
<?xml version="1.0"?>
<robot name="simple_humanoid">
  <link name="base_link">
    <visual>
      <geometry>
        <box size="0.2 0.2 0.2"/>
      </geometry>
    </visual>
    <collision>
      <geometry>
        <box size="0.2 0.2 0.2"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="1.0"/>
      <inertia ixx="0.01" ixy="0" ixz="0" iyy="0.01" iyz="0" izz="0.01"/>
    </inertial>
  </link>
</robot>
```

### 3. Test physics simulation
```bash
# Launch your robot model in Gazebo
gz sim -r -v 1 your_robot.sdf
```

## Basic Unity Visualization Setup

### 1. Create a new Unity project
1. Open Unity Hub
2. Create a new 3D project
3. Import Robotics packages via Package Manager

### 2. Import robot model
1. Import your robot model (FBX/OBJ format)
2. Set up materials and textures
3. Configure physics properties (mass, drag, etc.)

### 3. Set up basic scene
1. Add lighting (Directional Light for sun simulation)
2. Add camera with appropriate settings
3. Position robot model in the scene

## Sensor Simulation Basics

### LiDAR Simulation in Gazebo
Add a LiDAR sensor to your robot model:
```xml
<gazebo reference="sensor_link">
  <sensor name="lidar" type="ray">
    <ray>
      <scan>
        <horizontal>
          <samples>720</samples>
          <resolution>1</resolution>
          <min_angle>-1.570796</min_angle>
          <max_angle>1.570796</max_angle>
        </horizontal>
      </scan>
      <range>
        <min>0.1</min>
        <max>30.0</max>
        <resolution>0.01</resolution>
      </range>
    </ray>
    <plugin name="lidar_controller" filename="libgazebo_ros_ray_sensor.so">
      <ros>
        <namespace>/lidar</namespace>
        <remapping>~/out:=scan</remapping>
      </ros>
      <output_type>sensor_msgs/LaserScan</output_type>
    </plugin>
  </sensor>
</gazebo>
```

### Depth Camera Simulation
Add a depth camera to your robot:
```xml
<gazebo reference="camera_link">
  <sensor name="depth_camera" type="depth">
    <camera>
      <horizontal_fov>1.047</horizontal_fov>
      <image>
        <width>640</width>
        <height>480</height>
      </image>
      <clip>
        <near>0.1</near>
        <far>10</far>
      </clip>
    </camera>
    <plugin name="camera_controller" filename="libgazebo_ros_openni_kinect.so">
      <ros>
        <namespace>/camera</namespace>
        <remapping>~/depth/image_raw:=depth/image_raw</remapping>
      </ros>
    </plugin>
  </sensor>
</gazebo>
```

### IMU Simulation
Add an IMU sensor:
```xml
<gazebo reference="imu_link">
  <sensor name="imu_sensor" type="imu">
    <always_on>true</always_on>
    <update_rate>100</update_rate>
    <imu>
      <angular_velocity>
        <x>
          <noise type="gaussian">
            <mean>0.0</mean>
            <stddev>2e-4</stddev>
          </noise>
        </x>
        <y>
          <noise type="gaussian">
            <mean>0.0</mean>
            <stddev>2e-4</stddev>
          </noise>
        </y>
        <z>
          <noise type="gaussian">
            <mean>0.0</mean>
            <stddev>2e-4</stddev>
          </noise>
        </z>
      </angular_velocity>
      <linear_acceleration>
        <x>
          <noise type="gaussian">
            <mean>0.0</mean>
            <stddev>1.7e-2</stddev>
          </noise>
        </x>
        <y>
          <noise type="gaussian">
            <mean>0.0</mean>
            <stddev>1.7e-2</stddev>
          </noise>
        </y>
        <z>
          <noise type="gaussian">
            <mean>0.0</mean>
            <stddev>1.7e-2</stddev>
          </noise>
        </z>
      </linear_acceleration>
    </imu>
  </sensor>
</gazebo>
```

## Running Your First Simulation

### 1. Combine Gazebo and Unity
For a complete digital twin experience, you can run both simulations in parallel:
1. Start Gazebo simulation with physics
2. Run Unity for high-fidelity visualization
3. Use ROS 2 to synchronize data between both environments

### 2. Verify sensor outputs
Check that your sensors are publishing data:
```bash
# Check available topics
ros2 topic list

# Monitor LiDAR data
ros2 topic echo /lidar/scan sensor_msgs/msg/LaserScan

# Monitor camera data
ros2 topic echo /camera/depth/image_raw sensor_msgs/msg/Image

# Monitor IMU data
ros2 topic echo /imu/data sensor_msgs/msg/Imu
```

## Next Steps
After completing this quickstart:
1. Explore the detailed chapters on Gazebo Physics Simulation
2. Learn about Unity Environment setup and HRI
3. Deep dive into Sensor Simulation techniques
4. Practice with more complex humanoid robot models

## Troubleshooting
- If Gazebo doesn't launch, ensure your graphics drivers are up to date
- If sensors don't publish data, check ROS 2 network configuration
- If Unity scenes are slow, reduce rendering quality settings temporarily
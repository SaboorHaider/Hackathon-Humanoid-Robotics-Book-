---
sidebar_position: 2
---

# Gazebo Physics Simulation

## Introduction to Gazebo Physics

Gazebo is a powerful physics simulator that provides realistic simulation of robots in complex indoor and outdoor environments. It provides the tools to accurately and efficiently simulate populations of robots, sensors, and environments. For humanoid robotics, Gazebo serves as the foundation for testing robot behaviors in a safe, virtual environment before deploying to real hardware.

The physics engine in Gazebo enables accurate modeling of real-world physics, including:
- Gravity and its effects on robot movement
- Collision detection and response between objects
- Joint constraints and dynamics
- Contact forces and friction

## Physics Engine Fundamentals

Gazebo supports multiple physics engines, each with specific strengths for different types of simulations:

### ODE (Open Dynamics Engine)
- Most commonly used physics engine in Gazebo
- Excellent for rigid body simulation
- Good performance with stable numerical integration
- Well-suited for humanoid robot simulation

### Bullet Physics
- More modern physics engine
- Better handling of complex collision shapes
- Improved performance for certain scenarios
- Good for advanced collision detection

### DART (Dynamic Animation and Robotics Toolkit)
- Advanced physics engine with complex contact modeling
- Supports soft-body simulation
- Better handling of multi-body systems
- Good for research applications

### Configuring the Physics Engine

The physics engine is configured in the world file using the `<physics>` tag:

```xml
<physics type="ode">
  <max_step_size>0.001</max_step_size>
  <real_time_factor>1</real_time_factor>
  <real_time_update_rate>1000</real_time_update_rate>
  <gravity>0 0 -9.8</gravity>
</physics>
```

Key parameters:
- `max_step_size`: The maximum time step size for the physics update (seconds)
- `real_time_factor`: Desired rate of simulation time to real time (1x, 2x, etc.)
- `real_time_update_rate`: Rate at which physics updates occur (Hz)
- `gravity`: Gravitational acceleration vector (m/s²)

## Gravity Configuration in Gazebo

Gravity is a fundamental aspect of physics simulation that significantly impacts robot behavior. In Gazebo, gravity is configured as a 3D vector that represents acceleration due to gravity.

### Standard Gravity Configuration

The standard Earth gravity is configured as:

```xml
<gravity>0 0 -9.8</gravity>
```

This represents:
- 0 m/s² acceleration in the X direction
- 0 m/s² acceleration in the Y direction
- -9.8 m/s² acceleration in the Z direction (downward)

### Custom Gravity Scenarios

For different planetary bodies or special simulation scenarios, gravity can be adjusted:

```xml
<!-- Mars gravity (~3.71 m/s²) -->
<gravity>0 0 -3.71</gravity>

<!-- Zero gravity environment -->
<gravity>0 0 0</gravity>

<!-- Enhanced gravity for stress testing -->
<gravity>0 0 -19.6</gravity>
```

### Implementing Gravity in Robot Models

Robot models must be designed with appropriate physical properties to respond correctly to gravity:

```xml
<link name="base_link">
  <inertial>
    <mass value="10.0"/>
    <inertia ixx="0.4" ixy="0" ixz="0" iyy="0.4" iyz="0" izz="0.2"/>
  </inertial>
  <visual>
    <geometry>
      <cylinder length="0.2" radius="0.1"/>
    </geometry>
  </visual>
  <collision>
    <geometry>
      <cylinder length="0.2" radius="0.1"/>
    </geometry>
  </collision>
</link>
```

The mass and inertia properties are critical for realistic gravitational response.

## Collision Detection and Response

Collision detection is essential for realistic robot simulation, enabling proper interaction with the environment and other objects.

### Collision Geometry Types

Gazebo supports several collision geometry types:

#### Primitive Shapes
- **Box**: Rectangular collision shape
- **Cylinder**: Cylindrical collision shape
- **Sphere**: Spherical collision shape

```xml
<collision name="collision_box">
  <geometry>
    <box size="0.1 0.2 0.3"/>
  </geometry>
</collision>
```

#### Mesh Collisions
For complex shapes, mesh collision geometries can be used:

```xml
<collision name="collision_mesh">
  <geometry>
    <mesh filename="meshes/complex_shape.stl"/>
  </geometry>
</collision>
```

### Collision Properties

Fine-tuning collision behavior through surface properties:

```xml
<collision name="collision_surface">
  <geometry>
    <box size="1 1 0.1"/>
  </geometry>
  <surface>
    <friction>
      <ode>
        <mu>1.0</mu>
        <mu2>1.0</mu2>
        <slip1>0.0</slip1>
        <slip2>0.0</slip2>
      </ode>
    </friction>
    <bounce>
      <restitution_coefficient>0.2</restitution_coefficient>
      <threshold>100000</threshold>
    </bounce>
    <contact>
      <ode>
        <soft_cfm>0</soft_cfm>
        <soft_erp>0.2</soft_erp>
        <kp>1e+13</kp>
        <kd>1</kd>
        <max_vel>0.01</max_vel>
        <min_depth>0</min_depth>
      </ode>
    </contact>
  </surface>
</collision>
```

### Contact Sensors

For detailed collision monitoring, contact sensors can be implemented:

```xml
<sensor name="contact_sensor" type="contact">
  <contact>
    <collision>link_collision</collision>
  </contact>
  <update_rate>30</update_rate>
  <plugin name="contact_plugin" filename="libContactPlugin.so">
    <robotNamespace>/contact_test</robotNamespace>
  </plugin>
</sensor>
```

## Practical Example: Humanoid Robot Physics Setup

Let's create a basic humanoid robot configuration with proper physics properties:

```xml
<?xml version="1.0"?>
<robot name="simple_humanoid" xmlns:xacro="http://www.ros.org/wiki/xacro">
  <!-- Base link with proper physics properties -->
  <link name="base_link">
    <inertial>
      <mass value="5.0"/>
      <origin xyz="0 0 0.1"/>
      <inertia ixx="0.1" ixy="0" ixz="0" iyy="0.1" iyz="0" izz="0.05"/>
    </inertial>
    <visual>
      <origin xyz="0 0 0.1"/>
      <geometry>
        <cylinder length="0.2" radius="0.1"/>
      </geometry>
    </visual>
    <collision>
      <origin xyz="0 0 0.1"/>
      <geometry>
        <cylinder length="0.2" radius="0.1"/>
      </geometry>
    </collision>
  </link>

  <!-- Torso link -->
  <link name="torso">
    <inertial>
      <mass value="3.0"/>
      <origin xyz="0 0 0.2"/>
      <inertia ixx="0.05" ixy="0" ixz="0" iyy="0.05" iyz="0" izz="0.02"/>
    </inertial>
    <visual>
      <origin xyz="0 0 0.2"/>
      <geometry>
        <box size="0.2 0.2 0.4"/>
      </geometry>
    </visual>
    <collision>
      <origin xyz="0 0 0.2"/>
      <geometry>
        <box size="0.2 0.2 0.4"/>
      </geometry>
    </collision>
  </link>

  <!-- Joint connecting base to torso -->
  <joint name="base_torso_joint" type="fixed">
    <parent link="base_link"/>
    <child link="torso"/>
    <origin xyz="0 0 0.2"/>
  </joint>
</robot>
```

## Launching Gazebo with Physics Configuration

To launch Gazebo with your physics configuration:

```bash
# Launch with a specific world file
gz sim -r -v 1 my_world.sdf

# Launch with verbose output to see physics settings
gz sim -r -v 4 my_world.sdf

# Launch in paused mode for debugging
gz sim -r -v 1 --iterations 0 my_world.sdf
```

## Verification and Testing

To verify that your physics simulation behaves correctly:

1. **Gravity Test**: Load your robot model and verify it falls to the ground realistically when not constrained
2. **Collision Test**: Place objects near each other and verify they don't pass through each other
3. **Stability Test**: Check that the robot remains stable and doesn't exhibit unrealistic oscillations
4. **Performance Test**: Monitor simulation speed to ensure real-time performance

### Testing with Command Line Tools

```bash
# Monitor model states
gz topic -e -t /world/default/model/robot_name/pose

# Check physics parameters
gz service -s /gazebo/worlds/default/physics/get
```

## Troubleshooting Common Physics Issues

### Robot Falls Through Ground
- Check that the ground model has proper collision geometry
- Verify that the ground model is static (if intended to be fixed)
- Ensure collision detection is enabled

### Robot Jitters or Vibrates
- Adjust contact parameters (soft_erp, soft_cfm)
- Increase physics update rate
- Check for overlapping collision geometries

### Simulation Runs Too Slow
- Reduce physics update rate if accuracy allows
- Simplify collision geometries
- Check computer performance and graphics settings

## Code Examples and Snippets

### Basic Gazebo World Configuration
```xml
<?xml version="1.0" ?>
<sdf version="1.7">
  <world name="default">
    <!-- Physics engine configuration -->
    <physics type="ode">
      <max_step_size>0.001</max_step_size>
      <real_time_factor>1</real_time_factor>
      <real_time_update_rate>1000</real_time_update_rate>
      <gravity>0 0 -9.8</gravity>
    </physics>

    <!-- Include ground plane -->
    <include>
      <uri>model://ground_plane</uri>
    </include>

    <!-- Include sky -->
    <include>
      <uri>model://sun</uri>
    </include>

    <!-- Your robot model would be included here -->
    <!-- <include>
      <uri>model://your_robot</uri>
    </include> -->
  </world>
</sdf>
```

### Gravity Configuration Example
```xml
<!-- Standard Earth gravity -->
<gravity>0 0 -9.8</gravity>

<!-- For a humanoid robot walking simulation, you might want to adjust physics parameters -->
<physics type="ode">
  <gravity>0 0 -9.8</gravity>
  <ode>
    <solver>
      <type>quick</type>
      <iters>10</iters>
      <sor>1.3</sor>
    </solver>
    <constraints>
      <cfm>0.0</cfm>
      <erp>0.2</erp>
      <contact_max_correcting_vel>100.0</contact_max_correcting_vel>
      <contact_surface_layer>0.001</contact_surface_layer>
    </constraints>
  </ode>
</physics>
```

### Collision Properties Example for Humanoid Joints
```xml
<link name="upper_leg">
  <inertial>
    <mass value="2.0"/>
    <origin xyz="0 0 -0.15"/>
    <inertia ixx="0.01" ixy="0" ixz="0" iyy="0.01" iyz="0" izz="0.001"/>
  </inertial>
  <visual>
    <origin xyz="0 0 -0.15"/>
    <geometry>
      <cylinder length="0.3" radius="0.05"/>
    </geometry>
  </visual>
  <collision>
    <origin xyz="0 0 -0.15"/>
    <geometry>
      <cylinder length="0.3" radius="0.05"/>
    </geometry>
    <surface>
      <friction>
        <ode>
          <mu>0.5</mu>
          <mu2>0.5</mu2>
        </ode>
      </friction>
      <contact>
        <ode>
          <soft_cfm>0.01</soft_cfm>
          <soft_erp>0.2</soft_erp>
          <kp>1e+6</kp>
          <kd>100</kd>
        </ode>
      </contact>
    </surface>
  </collision>
</link>
```

## Additional Code Examples

### Robot Control Plugin Example
```xml
<!-- Complete robot control plugin configuration -->
<gazebo>
  <plugin name="gazebo_ros_control" filename="libgazebo_ros_control.so">
    <robotNamespace>/my_robot</robotNamespace>
    <robotSimType>gazebo_ros_control/DefaultRobotHWSim</robotSimType>
    <legacyModeNS>true</legacyModeNS>
  </plugin>
</gazebo>
```

### World Spawn Script Example
```bash
#!/bin/bash
# Script to spawn robot in Gazebo with physics parameters

# Launch Gazebo with specific world
gz sim -r -v 1 my_robot_world.sdf &

# Wait for Gazebo to load
sleep 5

# Spawn robot model
ros2 run gazebo_ros spawn_entity.py -file $(ros2 pkg prefix my_robot_description)/share/my_robot_description/robots/my_robot.urdf -entity my_robot -x 0 -y 0 -z 1

# Check that robot is spawned correctly
ros2 topic echo /my_robot/joint_states --field position --field velocity
```

## Summary

Physics simulation in Gazebo provides the foundation for realistic robot testing and validation. Proper configuration of gravity, collision detection, and physical properties is essential for meaningful simulation results. The next section will cover how to implement this physics simulation in Unity for high-fidelity visualization.
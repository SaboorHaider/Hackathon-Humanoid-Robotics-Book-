---
sidebar_position: 3
---

# Humanoid Robot Description & URDF

## Overview

Unified Robot Description Format (URDF) is an XML-based format used in ROS to describe robot models. It defines the physical and visual properties of a robot, including links, joints, and their relationships. For humanoid robots, URDF is essential for simulation, visualization, and control.

## Understanding URDF for Humanoid Modeling

### Basic URDF Structure

A URDF file describes a robot as a collection of rigid bodies (links) connected by joints. Each link can have visual, collision, and inertial properties, while joints define how links move relative to each other.

```xml
<?xml version="1.0"?>
<robot name="simple_humanoid">
  <!-- Base link -->
  <link name="base_link">
    <visual>
      <geometry>
        <box size="0.2 0.2 0.2"/>
      </geometry>
      <material name="blue">
        <color rgba="0 0 1 1"/>
      </material>
    </visual>
    <collision>
      <geometry>
        <box size="0.2 0.2 0.2"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="1"/>
      <inertia ixx="0.01" ixy="0" ixz="0" iyy="0.01" iyz="0" izz="0.01"/>
    </inertial>
  </link>

  <!-- Head link -->
  <link name="head">
    <visual>
      <geometry>
        <sphere radius="0.1"/>
      </geometry>
      <material name="white">
        <color rgba="1 1 1 1"/>
      </material>
    </visual>
  </link>

  <!-- Joint connecting base to head -->
  <joint name="neck_joint" type="fixed">
    <parent link="base_link"/>
    <child link="head"/>
    <origin xyz="0 0 0.2" rpy="0 0 0"/>
  </joint>
</robot>
```

### Key Components of URDF

1. **Links**: Represent rigid bodies of the robot
   - Visual: How the link appears in visualization
   - Collision: How the link interacts in physics simulation
   - Inertial: Physical properties for dynamics simulation

2. **Joints**: Define the connection between links
   - Fixed: No movement between links
   - Revolute: Single-axis rotation with limits
   - Continuous: Single-axis rotation without limits
   - Prismatic: Single-axis translation with limits
   - Floating: 6DOF movement (rarely used)
   - Planar: Movement in a plane

## Defining Joints, Links, and Sensors

### Link Definition

Each link in a humanoid robot should be carefully defined with appropriate visual and physical properties:

```xml
<link name="left_upper_arm">
  <visual>
    <origin xyz="0 0 -0.15" rpy="0 0 0"/>
    <geometry>
      <cylinder length="0.3" radius="0.05"/>
    </geometry>
    <material name="light_grey">
      <color rgba="0.7 0.7 0.7 1"/>
    </material>
  </visual>
  <collision>
    <origin xyz="0 0 -0.15" rpy="0 0 0"/>
    <geometry>
      <cylinder length="0.3" radius="0.05"/>
    </geometry>
  </collision>
  <inertial>
    <mass value="0.5"/>
    <origin xyz="0 0 -0.15" rpy="0 0 0"/>
    <inertia ixx="0.001" ixy="0" ixz="0" iyy="0.001" iyz="0" izz="0.002"/>
  </inertial>
</link>
```

### Joint Definition

Joints for humanoid robots require careful consideration of range of motion and physical constraints:

```xml
<joint name="left_shoulder_pitch" type="revolute">
  <parent link="torso"/>
  <child link="left_upper_arm"/>
  <origin xyz="0.05 0.15 0" rpy="0 0 0"/>
  <axis xyz="1 0 0"/>
  <limit lower="-1.57" upper="1.57" effort="100" velocity="3"/>
  <dynamics damping="1.0" friction="0.1"/>
</joint>

<joint name="left_elbow" type="revolute">
  <parent link="left_upper_arm"/>
  <child link="left_lower_arm"/>
  <origin xyz="0 0 -0.3" rpy="0 0 0"/>
  <axis xyz="0 1 0"/>
  <limit lower="0" upper="2.36" effort="50" velocity="3"/>
  <dynamics damping="0.5" friction="0.1"/>
</joint>
```

### Sensor Integration

Sensors can be added to links to provide perception capabilities:

```xml
<!-- IMU sensor on the torso -->
<gazebo reference="torso">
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

## Complete Humanoid Example

Here's a more complete example of a simple humanoid robot:

```xml
<?xml version="1.0"?>
<robot name="simple_humanoid" xmlns:xacro="http://www.ros.org/wiki/xacro">
  <!-- Materials -->
  <material name="blue">
    <color rgba="0.0 0.0 1.0 1.0"/>
  </material>
  <material name="black">
    <color rgba="0.0 0.0 0.0 1.0"/>
  </material>
  <material name="white">
    <color rgba="1.0 1.0 1.0 1.0"/>
  </material>

  <!-- Base link -->
  <link name="base_link">
    <visual>
      <geometry>
        <box size="0.1 0.1 0.1"/>
      </geometry>
      <material name="white"/>
    </visual>
    <collision>
      <geometry>
        <box size="0.1 0.1 0.1"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="1"/>
      <inertia ixx="0.01" ixy="0" ixz="0" iyy="0.01" iyz="0" izz="0.01"/>
    </inertial>
  </link>

  <!-- Torso -->
  <link name="torso">
    <visual>
      <origin xyz="0 0 0.3" rpy="0 0 0"/>
      <geometry>
        <box size="0.2 0.15 0.6"/>
      </geometry>
      <material name="blue"/>
    </visual>
    <collision>
      <origin xyz="0 0 0.3" rpy="0 0 0"/>
      <geometry>
        <box size="0.2 0.15 0.6"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="5"/>
      <origin xyz="0 0 0.3" rpy="0 0 0"/>
      <inertia ixx="0.1" ixy="0" ixz="0" iyy="0.1" iyz="0" izz="0.05"/>
    </inertial>
  </link>

  <joint name="base_to_torso" type="fixed">
    <parent link="base_link"/>
    <child link="torso"/>
    <origin xyz="0 0 0.05" rpy="0 0 0"/>
  </joint>

  <!-- Head -->
  <link name="head">
    <visual>
      <origin xyz="0 0 0.1" rpy="0 0 0"/>
      <geometry>
        <sphere radius="0.1"/>
      </geometry>
      <material name="white"/>
    </visual>
    <collision>
      <origin xyz="0 0 0.1" rpy="0 0 0"/>
      <geometry>
        <sphere radius="0.1"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="1"/>
      <origin xyz="0 0 0.1" rpy="0 0 0"/>
      <inertia ixx="0.004" ixy="0" ixz="0" iyy="0.004" iyz="0" izz="0.004"/>
    </inertial>
  </link>

  <joint name="neck_joint" type="fixed">
    <parent link="torso"/>
    <child link="head"/>
    <origin xyz="0 0 0.6" rpy="0 0 0"/>
  </joint>

  <!-- Left Arm -->
  <link name="left_upper_arm">
    <visual>
      <origin xyz="0 0 -0.15" rpy="0 0 0"/>
      <geometry>
        <cylinder length="0.3" radius="0.05"/>
      </geometry>
      <material name="white"/>
    </visual>
    <collision>
      <origin xyz="0 0 -0.15" rpy="0 0 0"/>
      <geometry>
        <cylinder length="0.3" radius="0.05"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="0.5"/>
      <origin xyz="0 0 -0.15" rpy="0 0 0"/>
      <inertia ixx="0.001" ixy="0" ixz="0" iyy="0.001" iyz="0" izz="0.002"/>
    </inertial>
  </link>

  <link name="left_lower_arm">
    <visual>
      <origin xyz="0 0 -0.15" rpy="0 0 0"/>
      <geometry>
        <cylinder length="0.3" radius="0.04"/>
      </geometry>
      <material name="white"/>
    </visual>
    <collision>
      <origin xyz="0 0 -0.15" rpy="0 0 0"/>
      <geometry>
        <cylinder length="0.3" radius="0.04"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="0.3"/>
      <origin xyz="0 0 -0.15" rpy="0 0 0"/>
      <inertia ixx="0.0005" ixy="0" ixz="0" iyy="0.0005" iyz="0" izz="0.001"/>
    </inertial>
  </link>

  <joint name="left_shoulder" type="revolute">
    <parent link="torso"/>
    <child link="left_upper_arm"/>
    <origin xyz="0.125 0.075 0.3" rpy="0 0 0"/>
    <axis xyz="0 1 0"/>
    <limit lower="-1.57" upper="1.57" effort="50" velocity="3"/>
  </joint>

  <joint name="left_elbow" type="revolute">
    <parent link="left_upper_arm"/>
    <child link="left_lower_arm"/>
    <origin xyz="0 0 -0.3" rpy="0 0 0"/>
    <axis xyz="0 1 0"/>
    <limit lower="-1.57" upper="1.57" effort="30" velocity="3"/>
  </joint>
</robot>
```

## Integration with ROS 2 Nodes

URDF models can be loaded into ROS 2 systems and used with various ROS 2 packages:

### Robot State Publisher

The robot_state_publisher package takes a URDF and joint positions and publishes the appropriate TF transforms:

```python
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
from tf2_ros import TransformBroadcaster
import math

class URDFController(Node):
    def __init__(self):
        super().__init__('urdf_controller')

        # Initialize transform broadcaster
        self.tf_broadcaster = TransformBroadcaster(self)

        # Subscribe to joint states
        self.joint_subscription = self.create_subscription(
            JointState,
            'joint_states',
            self.joint_state_callback,
            10)

        # Timer to publish transforms
        self.timer = self.create_timer(0.05, self.publish_transforms)  # 20 Hz

        # Store joint positions
        self.joint_positions = {}

        # Publish static transforms from URDF at startup
        self.publish_static_transforms()

    def joint_state_callback(self, msg):
        # Process joint states and store positions
        for i, name in enumerate(msg.name):
            if i < len(msg.position):
                self.joint_positions[name] = msg.position[i]

    def publish_static_transforms(self):
        # This would typically load the URDF and publish static transforms
        # For now, we'll publish a simple static transform
        import tf2_ros
        from geometry_msgs.msg import TransformStamped

        t = TransformStamped()
        t.header.stamp = self.get_clock().now().to_msg()
        t.header.frame_id = 'world'
        t.child_frame_id = 'base_link'
        t.transform.translation.x = 0.0
        t.transform.translation.y = 0.0
        t.transform.translation.z = 0.0
        t.transform.rotation.x = 0.0
        t.transform.rotation.y = 0.0
        t.transform.rotation.z = 0.0
        t.transform.rotation.w = 1.0

        self.tf_broadcaster.sendTransform(t)

    def publish_transforms(self):
        # Publish dynamic transforms based on joint positions
        for joint_name, position in self.joint_positions.items():
            # Create and publish transform for each joint
            # This is a simplified example - in practice, you'd calculate
            # transforms based on URDF kinematics
            pass

def main():
    rclpy.init()
    urdf_controller = URDFController()

    try:
        rclpy.spin(urdf_controller)
    except KeyboardInterrupt:
        pass
    finally:
        urdf_controller.destroy_node()
        rclpy.shutdown()
```

### Joint State Publisher

For simulating joint movements in a humanoid robot:

```python
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
from std_msgs.msg import Header
import math

class JointStatePublisher(Node):
    def __init__(self):
        super().__init__('joint_state_publisher')

        self.publisher = self.create_publisher(JointState, 'joint_states', 10)

        # Timer for publishing joint states
        self.timer = self.create_timer(0.05, self.publish_joint_states)  # 20 Hz

        # Simulate some joint names for a humanoid robot
        self.joint_names = [
            'left_hip_pitch', 'left_hip_roll', 'left_hip_yaw',
            'left_knee', 'left_ankle_pitch', 'left_ankle_roll',
            'right_hip_pitch', 'right_hip_roll', 'right_hip_yaw',
            'right_knee', 'right_ankle_pitch', 'right_ankle_roll',
            'left_shoulder_pitch', 'left_shoulder_roll', 'left_shoulder_yaw', 'left_elbow',
            'right_shoulder_pitch', 'right_shoulder_roll', 'right_shoulder_yaw', 'right_elbow'
        ]

        self.time = 0.0

    def publish_joint_states(self):
        # Create joint state message
        msg = JointState()
        msg.header = Header()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.name = self.joint_names
        msg.position = []

        # Simulate some oscillating joint positions
        for i, name in enumerate(self.joint_names):
            # Create a unique oscillation pattern for each joint
            position = math.sin(self.time + i * 0.1) * 0.5
            msg.position.append(position)

        # Update time for next iteration
        self.time += 0.05

        # Publish joint states
        self.publisher.publish(msg)

def main():
    rclpy.init()
    jsp = JointStatePublisher()

    try:
        rclpy.spin(jsp)
    except KeyboardInterrupt:
        pass
    finally:
        jsp.destroy_node()
        rclpy.shutdown()
```

### URDF Loading and Processing

Loading and using URDF files in ROS 2 nodes:

```python
import rclpy
from rclpy.node import Node
import xacro
from urdf_parser_py.urdf import URDF
import os

class URDFProcessor(Node):
    def __init__(self):
        super().__init__('urdf_processor')

        # Load URDF from file
        self.robot_model = self.load_urdf_from_file()

        if self.robot_model:
            self.get_logger().info(f'Loaded robot model: {self.robot_model.name}')
            self.get_logger().info(f'Number of links: {len(self.robot_model.links)}')
            self.get_logger().info(f'Number of joints: {len(self.robot_model.joints)}')

    def load_urdf_from_file(self):
        """Load URDF from a file and return the robot model"""
        try:
            # Path to URDF file (adjust as needed)
            urdf_path = os.path.join(os.getcwd(), 'urdf', 'humanoid_robot.urdf')

            # If the file is a .xacro, process it first
            if urdf_path.endswith('.xacro'):
                doc = xacro.parse(open(urdf_path))
                xacro.process_doc(doc)
                robot_desc = doc.toprettyxml(indent='  ')
                return URDF.from_xml_string(robot_desc)
            else:
                # Load directly if it's a URDF file
                with open(urdf_path, 'r') as file:
                    robot_desc = file.read()
                    return URDF.from_xml_string(robot_desc)
        except Exception as e:
            self.get_logger().error(f'Failed to load URDF: {e}')
            return None

    def get_joint_limits(self, joint_name):
        """Get joint limits from the URDF model"""
        if not self.robot_model:
            return None

        for joint in self.robot_model.joints:
            if joint.name == joint_name:
                return {
                    'lower': joint.limit.lower if joint.limit else None,
                    'upper': joint.limit.upper if joint.limit else None,
                    'effort': joint.limit.effort if joint.limit else None,
                    'velocity': joint.limit.velocity if joint.limit else None
                }
        return None

    def get_link_mass(self, link_name):
        """Get mass of a link from the URDF model"""
        if not self.robot_model:
            return None

        for link in self.robot_model.links:
            if link.name == link_name:
                if link.inertial:
                    return link.inertial.mass
        return None

def main():
    rclpy.init()
    processor = URDFProcessor()

    # Example: Get information about specific joints
    if processor.robot_model:
        hip_limits = processor.get_joint_limits('left_hip_pitch')
        if hip_limits:
            processor.get_logger().info(f'Left hip pitch limits: {hip_limits}')

    processor.destroy_node()
    rclpy.shutdown()
```

## Best Practices for Humanoid Robot Modeling

### Design Principles

1. **Consistent Naming**: Use a consistent naming convention for links and joints
   - Example: `left_arm_upper`, `left_arm_lower`, `left_elbow_joint`
   - Use prefixes like `left_`, `right_`, `front_`, `rear_` for symmetry

2. **Realistic Dimensions**: Use realistic physical dimensions based on actual robot
   - Research anthropometric data for human-like proportions
   - Consider manufacturing constraints and available actuators

3. **Proper Inertial Properties**: Accurate inertial properties for stable simulation
   - Calculate mass based on materials and volumes
   - Use CAD software to compute inertial tensors
   - Verify that the center of mass is in the right location

### Joint Configuration

4. **Joint Limits**: Set appropriate joint limits based on physical constraints
   - Research human joint ranges of motion as reference
   - Account for mechanical stops and actuator limitations
   - Consider safety margins in the limits

5. **Degrees of Freedom**: Balance functionality with complexity
   - More DOF allows for more natural movement but increases control complexity
   - Consider the minimum DOF required for your specific tasks
   - Ensure each DOF serves a functional purpose

### Simulation Considerations

6. **Collision Avoidance**: Consider collision geometry for planning
   - Use simplified collision geometry for performance
   - Ensure collision shapes accurately represent physical limits
   - Test for self-collisions in common poses

7. **Gazebo Integration**: If using Gazebo simulation
   - Add appropriate Gazebo plugins for sensors and actuators
   - Configure realistic friction and damping parameters
   - Use appropriate materials for visual appearance

### Advanced Techniques

8. **Xacro for Complex Models**: Use Xacro for parameterized and modular URDFs
   - Define macros for repeated elements (like fingers)
   - Use parameters to easily modify robot dimensions
   - Include other Xacro files to modularize complex robots

9. **Simplified Models**: Create simplified versions for different use cases
   - Use detailed models for simulation
   - Create simplified models for motion planning
   - Have collision-free models for visualization

10. **Documentation**: Document your URDF clearly
    - Comment complex kinematic chains
    - Explain the coordinate frames used
    - Provide reference images showing the model

## Summary

This chapter covered the fundamentals of URDF for humanoid robot modeling, including how to define links, joints, and sensors. We explored a complete example of a humanoid robot and discussed integration with ROS 2 nodes through robot_state_publisher, joint_state_publisher, and URDF processing. We also covered best practices for creating effective humanoid robot models. Understanding URDF is crucial for working with humanoid robots in ROS 2 environments, enabling proper simulation, visualization, and control.
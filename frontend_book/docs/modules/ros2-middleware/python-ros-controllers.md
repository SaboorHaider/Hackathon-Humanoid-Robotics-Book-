---
sidebar_position: 2
---

# Python Agents & ROS Controllers (rclpy)

## Overview

This chapter focuses on connecting AI agents to ROS 2 using Python controllers. The `rclpy` library is the Python client library for ROS 2, providing a Python API for creating ROS 2 nodes, publishers, subscribers, services, and other ROS 2 concepts.

## Connecting AI Agents to ROS 2

### Basic Node Structure

A ROS 2 node written in Python follows a standard structure that includes initialization, parameter setup, and the main execution loop. Here's a basic example of how to structure a node:

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class AIController(Node):
    def __init__(self):
        super().__init__('ai_controller')

        # Create publisher for sending commands to robot
        self.publisher_ = self.create_publisher(String, 'robot_commands', 10)

        # Create subscriber for receiving sensor data
        self.subscription = self.create_subscription(
            String,
            'sensor_data',
            self.listener_callback,
            10)

        # Timer for AI decision making
        self.timer = self.create_timer(0.1, self.ai_decision_callback)

        self.get_logger().info('AI Controller initialized')

    def listener_callback(self, msg):
        # Process incoming sensor data
        self.get_logger().info(f'Received sensor data: {msg.data}')
        # Here you would typically update the AI agent's state

    def ai_decision_callback(self):
        # This is where the AI logic would go
        # For now, we'll just send a simple command
        msg = String()
        msg.data = 'AI decision: move forward'
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: {msg.data}')

def main(args=None):
    rclpy.init(args=args)
    ai_controller = AIController()

    try:
        rclpy.spin(ai_controller)
    except KeyboardInterrupt:
        pass
    finally:
        ai_controller.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### Writing Python Scripts for Robot Control

When writing Python scripts for robot control, it's important to follow best practices for reliability and safety:

1. **Error Handling**: Always include proper error handling for communication failures
2. **Safety Checks**: Implement safety checks before executing robot commands
3. **State Management**: Keep track of robot state to make informed decisions
4. **Logging**: Use ROS 2's logging system for debugging and monitoring

### Advanced Control Patterns

#### Action-Based Control

For long-running tasks that require feedback, use ROS 2 actions:

```python
import rclpy
from rclpy.action import ActionClient
from rclpy.node import Node
from example_interfaces.action import Fibonacci

class RobotActionClient(Node):
    def __init__(self):
        super().__init__('robot_action_client')
        self._action_client = ActionClient(
            self,
            Fibonacci,
            'fibonacci'
        )

    def send_goal(self, order):
        goal_msg = Fibonacci.Goal()
        goal_msg.order = order

        self._action_client.wait_for_server()
        self._send_goal_future = self._action_client.send_goal_async(
            goal_msg,
            feedback_callback=self.feedback_callback)

        self._send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info('Goal rejected :(')
            return

        self.get_logger().info('Goal accepted :)')

        self._get_result_future = goal_handle.get_result_async()
        self._get_result_future.add_done_callback(self.get_result_callback)

    def feedback_callback(self, feedback_msg):
        feedback = feedback_msg.feedback
        self.get_logger().info(f'Received feedback: {feedback.partial_sequence}')

    def get_result_callback(self, future):
        result = future.result().result
        self.get_logger().info(f'Result: {result.sequence}')
        rclpy.shutdown()
```

#### Parameter-Based Configuration

Use ROS 2 parameters to configure your AI agents:

```python
import rclpy
from rclpy.node import Node
from rclpy.parameter import Parameter

class ConfigurableAI(Node):
    def __init__(self):
        super().__init__('configurable_ai')

        # Declare parameters with default values
        self.declare_parameter('ai_algorithm', 'dqn')
        self.declare_parameter('learning_rate', 0.001)
        self.declare_parameter('exploration_rate', 0.1)

        # Access parameter values
        self.algorithm = self.get_parameter('ai_algorithm').value
        self.learning_rate = self.get_parameter('learning_rate').value
        self.exploration_rate = self.get_parameter('exploration_rate').value

        self.get_logger().info(f'AI configured with algorithm: {self.algorithm}')
```

## Examples of Command Execution and Sensor Feedback

### Simple Command Publisher

```python
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class RobotCommander(Node):
    def __init__(self):
        super().__init__('robot_commander')
        self.publisher_ = self.create_publisher(Twist, 'cmd_vel', 10)

    def move_robot(self, linear_x=0.0, angular_z=0.0):
        msg = Twist()
        msg.linear.x = linear_x
        msg.angular.z = angular_z
        self.publisher_.publish(msg)
        self.get_logger().info(f'Sent command: linear={linear_x}, angular={angular_z}')

def main():
    rclpy.init()
    commander = RobotCommander()

    # Move robot forward
    commander.move_robot(linear_x=0.5)

    # Turn robot
    commander.move_robot(angular_z=0.3)

    commander.destroy_node()
    rclpy.shutdown()
```

### Sensor Data Subscriber

```python
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
import numpy as np

class SensorProcessor(Node):
    def __init__(self):
        super().__init__('sensor_processor')
        self.subscription = self.create_subscription(
            LaserScan,
            'scan',
            self.scan_callback,
            10)
        self.subscription  # prevent unused variable warning

    def scan_callback(self, msg):
        # Process laser scan data
        ranges = np.array(msg.ranges)

        # Filter out invalid readings
        valid_ranges = ranges[np.isfinite(ranges)]

        if len(valid_ranges) > 0:
            min_distance = np.min(valid_ranges)
            self.get_logger().info(f'Minimum obstacle distance: {min_distance:.2f}m')

            # AI decision based on sensor data
            if min_distance < 0.5:
                self.get_logger().warn('Obstacle detected! Taking evasive action.')

def main():
    rclpy.init()
    processor = SensorProcessor()
    rclpy.spin(processor)
    processor.destroy_node()
    rclpy.shutdown()
```

## Best Practices for AI Integration

1. **Modular Design**: Keep AI logic separate from ROS 2 communication
2. **State Synchronization**: Ensure AI agent state is synchronized with robot state
3. **Safety First**: Implement safety checks before executing commands
4. **Performance Monitoring**: Monitor AI performance and robot response times
5. **Logging and Debugging**: Log AI decisions and their outcomes for debugging

## Examples of Command Execution and Sensor Feedback

### Complete Example: AI-Controlled Robot Navigation

Here's a complete example that demonstrates an AI agent controlling a robot with sensor feedback:

```python
#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan
from std_msgs.msg import String
import numpy as np
import math

class AINavigationNode(Node):
    def __init__(self):
        super().__init__('ai_navigation_node')

        # Publishers and subscribers
        self.cmd_vel_publisher = self.create_publisher(Twist, 'cmd_vel', 10)
        self.scan_subscriber = self.create_subscription(
            LaserScan, 'scan', self.scan_callback, 10)
        self.status_publisher = self.create_publisher(String, 'ai_status', 10)

        # Robot state
        self.laser_data = None
        self.obstacle_detected = False
        self.target_reached = False

        # Navigation parameters
        self.linear_speed = 0.3
        self.angular_speed = 0.5
        self.safe_distance = 0.6

        # Timer for AI decision making
        self.timer = self.create_timer(0.1, self.ai_navigation_callback)

        self.get_logger().info('AI Navigation Node initialized')

    def scan_callback(self, msg):
        """Process laser scan data for obstacle detection"""
        self.laser_data = np.array(msg.ranges)

        # Filter out invalid readings (inf or nan)
        valid_ranges = self.laser_data[np.isfinite(self.laser_data)]

        if len(valid_ranges) > 0:
            min_distance = np.min(valid_ranges)
            self.obstacle_detected = min_distance < self.safe_distance

            # Log obstacle status
            if self.obstacle_detected:
                self.get_logger().warn(f'Obstacle detected at {min_distance:.2f}m')
            else:
                self.get_logger().info(f'Path clear, min distance: {min_distance:.2f}m')

    def ai_navigation_callback(self):
        """Main AI navigation logic"""
        if self.laser_data is None:
            return

        cmd_msg = Twist()

        if self.obstacle_detected:
            # Obstacle avoidance behavior
            cmd_msg.linear.x = 0.0
            cmd_msg.angular.z = self.angular_speed  # Turn to avoid
            status = "OBSTACLE_AVOIDANCE"
        else:
            # Move forward
            cmd_msg.linear.x = self.linear_speed
            cmd_msg.angular.z = 0.0
            status = "FORWARD_MOVEMENT"

        # Publish command
        self.cmd_vel_publisher.publish(cmd_msg)

        # Publish status
        status_msg = String()
        status_msg.data = status
        self.status_publisher.publish(status_msg)

def main():
    rclpy.init()
    ai_nav_node = AINavigationNode()

    try:
        rclpy.spin(ai_nav_node)
    except KeyboardInterrupt:
        pass
    finally:
        ai_nav_node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### Advanced AI Integration: Machine Learning with ROS 2

For more sophisticated AI integration, you can incorporate machine learning models:

```python
#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, LaserScan
from geometry_msgs.msg import Twist
from std_msgs.msg import String
import numpy as np
from cv_bridge import CvBridge
import cv2

class MLNavigationNode(Node):
    def __init__(self):
        super().__init__('ml_navigation_node')

        # Initialize CV bridge
        self.bridge = CvBridge()

        # Publishers and subscribers
        self.cmd_vel_publisher = self.create_publisher(Twist, 'cmd_vel', 10)
        self.image_subscriber = self.create_subscription(
            Image, 'camera/image_raw', self.image_callback, 10)
        self.scan_subscriber = self.create_subscription(
            LaserScan, 'scan', self.scan_callback, 10)

        # ML model placeholder (in practice, load your trained model)
        self.ml_model_loaded = False

        # Timer for ML-based decision making
        self.timer = self.create_timer(0.2, self.ml_decision_callback)

        self.latest_image = None
        self.latest_scan = None

        self.get_logger().info('ML Navigation Node initialized')

    def image_callback(self, msg):
        """Process camera images for visual AI"""
        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, "bgr8")
            self.latest_image = cv_image
        except Exception as e:
            self.get_logger().error(f'Error processing image: {e}')

    def scan_callback(self, msg):
        """Process laser scan data"""
        self.latest_scan = msg

    def preprocess_sensor_data(self):
        """Preprocess sensor data for ML model"""
        if self.latest_scan is None:
            return None

        # Extract relevant features from laser scan
        ranges = np.array(self.latest_scan.ranges)
        valid_ranges = ranges[np.isfinite(ranges)]

        # Create feature vector
        features = {
            'min_distance': np.min(valid_ranges) if len(valid_ranges) > 0 else float('inf'),
            'front_distance': np.mean(ranges[300:420]) if len(ranges) > 420 else float('inf'),  # Front 60 degrees
            'left_distance': np.mean(ranges[540:660]) if len(ranges) > 660 else float('inf'),  # Left side
            'right_distance': np.mean(ranges[180:300]) if len(ranges) > 300 else float('inf'),  # Right side
        }

        return features

    def ml_decision_callback(self):
        """ML-based navigation decision"""
        features = self.preprocess_sensor_data()
        if features is None:
            return

        # Simple rule-based decision (replace with actual ML model)
        cmd_msg = Twist()

        if features['min_distance'] < 0.5:
            # Emergency stop or turn
            cmd_msg.angular.z = 0.5  # Turn right
        elif features['front_distance'] < 1.0:
            # Slow down and turn slightly
            cmd_msg.linear.x = 0.2
            cmd_msg.angular.z = 0.1
        else:
            # Move forward at normal speed
            cmd_msg.linear.x = 0.5
            cmd_msg.angular.z = 0.0

        self.cmd_vel_publisher.publish(cmd_msg)

def main():
    rclpy.init()
    ml_nav_node = MLNavigationNode()

    try:
        rclpy.spin(ml_nav_node)
    except KeyboardInterrupt:
        pass
    finally:
        ml_nav_node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Best Practices for AI Integration

1. **Modular Design**: Keep AI logic separate from ROS 2 communication
2. **State Synchronization**: Ensure AI agent state is synchronized with robot state
3. **Safety First**: Implement safety checks before executing commands
4. **Performance Monitoring**: Monitor AI performance and robot response times
5. **Logging and Debugging**: Log AI decisions and their outcomes for debugging

## Summary

This chapter covered how to connect AI agents to ROS 2 using Python controllers. We explored basic node structures, advanced control patterns, and practical examples of command execution and sensor feedback. We also looked at how to integrate machine learning models with ROS 2 for more sophisticated robot control. In the next chapter, we'll dive into URDF and humanoid robot modeling.
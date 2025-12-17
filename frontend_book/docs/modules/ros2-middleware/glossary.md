---
sidebar_position: 5
---

# Glossary of ROS 2 Terms

This glossary provides definitions for key terms used throughout the ROS 2 Middleware Module.

## A

**Action**: A ROS 2 communication pattern that provides feedback during long-running tasks, with goals, results, and continuous feedback.

**AI Agent**: A software component that implements artificial intelligence logic and interacts with the environment through sensors and actuators.

## B

**Bridge**: A component that connects different communication systems or protocols, such as ROS 1 to ROS 2 bridges.

## C

**Client Library**: Software libraries that provide ROS 2 functionality in different programming languages (e.g., rclpy for Python, rclcpp for C++).

**Composable Node**: A node designed to be combined with other nodes in the same process to reduce communication overhead.

**Compute Graph**: The network of nodes, topics, services, and actions that make up a ROS 2 system.

## D

**DDS (Data Distribution Service)**: A middleware standard that ROS 2 uses for communication between nodes.

**Domain**: A logical partition in ROS 2 that allows multiple sets of nodes to operate independently on the same network.

## E

**Executor**: A component that manages the execution of callbacks from subscriptions, services, timers, and other ROS 2 entities.

## F

**Future**: An object used in asynchronous programming to represent a value that will be available at some point in the future.

## G

**Graph**: The visualization of the relationships between nodes, topics, services, and actions in a ROS 2 system.

## J

**Joint**: In URDF, a connection between two links that defines how they can move relative to each other.

## L

**Launch File**: A configuration file that defines how to start multiple ROS 2 nodes with specific parameters and configurations.

**Lifecycle Node**: A node that implements a state machine with defined transitions for initialization, activation, and deactivation.

**Link**: In URDF, a rigid body with visual, collision, and inertial properties.

## M

**Middleware**: Software that provides common services and capabilities to applications beyond what's offered by the operating system.

**Message**: A data structure passed between nodes in ROS 2, defined in `.msg` files.

## N

**Node**: An executable that uses ROS 2 to communicate with other nodes; the basic unit of computation in ROS 2.

## P

**Parameter**: A configuration value that can be set at runtime and accessed by nodes.

**Publisher**: A node that sends messages on a topic.

## Q

**QoS (Quality of Service)**: A set of policies that define how messages are delivered in terms of reliability, durability, and other characteristics.

## R

**rclpy**: The Python client library for ROS 2.

**Real-time**: Systems that guarantee response within specified time constraints.

**Robot State Publisher**: A ROS 2 package that takes joint positions and publishes the appropriate TF transforms.

## S

**Service**: A ROS 2 communication pattern that provides request/reply interaction between nodes.

**Subscriber**: A node that receives messages from a topic.

## T

**TF (Transforms)**: A system for tracking coordinate frames and transformations over time in ROS.

**Topic**: A named bus over which nodes exchange messages.

## U

**URDF (Unified Robot Description Format)**: An XML-based format for representing robot models including links, joints, and other properties.

## W

**Workspace**: A directory containing ROS 2 packages that are built together.

## X

**Xacro**: An XML macro language that enhances URDF with features like variable substitution, mathematical expressions, and macro definitions.
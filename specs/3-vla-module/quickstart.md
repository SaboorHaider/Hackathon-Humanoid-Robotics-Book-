# Quickstart Guide: Vision-Language-Action (VLA) Module

**Feature**: 3-vla-module
**Date**: 2025-12-17
**Status**: Draft

## Overview

This guide provides a quick setup and initial run of the Vision-Language-Action (VLA) module for humanoid robots. The module enables voice-controlled robot interaction through OpenAI Whisper for voice processing, LLM-based cognitive planning, and ROS 2 action execution.

## Prerequisites

- Ubuntu 22.04 LTS or later
- ROS 2 Humble Hawksbill installed
- Python 3.8 or higher
- NVIDIA GPU with CUDA support (for Isaac components)
- OpenAI API key (for Whisper and LLM services)
- Microphone for voice input
- Compatible humanoid robot or simulation environment

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd <repository-name>
```

### 2. Set Up ROS 2 Environment

```bash
# Source ROS 2 Humble
source /opt/ros/humble/setup.bash

# Create workspace if needed
mkdir -p ~/vla_ws/src
cd ~/vla_ws
colcon build
source install/setup.bash
```

### 3. Install Python Dependencies

```bash
pip install openai
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
pip install speech-recognition
pip install transformers
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```bash
OPENAI_API_KEY=your_openai_api_key_here
ROS_DOMAIN_ID=42
WHISPER_MODEL=base  # or tiny, small, medium, large
```

## Basic Usage

### 1. Launch the VLA System

```bash
# Terminal 1: Launch the robot/simulation
ros2 launch vla_bringup vla_system.launch.py

# Terminal 2: Start the VLA service
cd src/vla
python -m voice_processor.main
```

### 2. Issue Voice Commands

The system will listen for voice commands. Try:

- "Move forward 1 meter"
- "Turn left"
- "Pick up the red block"
- "Go to the kitchen"

### 3. Monitor Execution

Watch the robot execute commands and check logs:

```bash
# View system logs
ros2 topic echo /vla/status

# View action sequences
ros2 topic echo /vla/action_sequence
```

## Development Setup

### 1. Running in Simulation

```bash
# Launch with Isaac Sim
ros2 launch vla_simulation vla_isaac_sim.launch.py

# Or launch with Gazebo
ros2 launch vla_simulation vla_gazebo.launch.py
```

### 2. Testing Components

```bash
# Test voice processing only
python -m tests.voice_processor.test_voice_input

# Test cognitive planning
python -m tests.cognitive_planner.test_planning

# Run all unit tests
pytest tests/
```

## Configuration Options

### Voice Processing Settings

```python
# In config/voice_config.yaml
voice_processor:
  model: "base"           # Whisper model: tiny, base, small, medium, large
  sample_rate: 16000      # Audio sample rate
  chunk_size: 1024        # Audio chunk size for streaming
  language: "en"          # Language code
  timeout: 5.0            # Timeout for voice input
```

### Cognitive Planning Settings

```python
# In config/planning_config.yaml
cognitive_planner:
  llm_model: "gpt-3.5-turbo"  # or other supported models
  max_tokens: 500              # Maximum tokens for response
  temperature: 0.3             # LLM creativity parameter
  action_timeout: 30.0         # Timeout for action execution
```

## Troubleshooting

### Common Issues

1. **Microphone not detected**:
   ```bash
   # Check audio devices
   arecord -l
   # Set correct device in config
   ```

2. **ROS 2 nodes not communicating**:
   ```bash
   # Verify ROS domain
   echo $ROS_DOMAIN_ID
   # Check available nodes
   ros2 node list
   ```

3. **Voice recognition poor quality**:
   - Ensure quiet environment
   - Check microphone placement
   - Try different Whisper model

## Next Steps

1. Follow the detailed tutorials in the documentation
2. Customize the action vocabulary for your specific robot
3. Train the system with domain-specific commands
4. Integrate with your specific humanoid robot platform
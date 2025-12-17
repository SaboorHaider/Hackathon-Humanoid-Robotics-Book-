---
sidebar_position: 2
---

# Voice-to-Action: OpenAI Whisper Integration

## Overview

The Voice-to-Action component is the foundational layer of the Vision-Language-Action system. It enables humanoid robots to understand and process natural language voice commands using OpenAI Whisper technology. This chapter covers the integration of Whisper for accurate speech-to-text conversion in robotics applications.

## Key Concepts

### Speech-to-Text Processing

The voice processing system converts spoken commands into actionable text that can be interpreted by the robot's cognitive planning system. The system must achieve high accuracy (>90%) while operating in real-time (response within 2 seconds).

### Audio Input Requirements

For optimal performance, the system requires:

- High-quality microphone input
- Noise reduction capabilities
- Real-time streaming audio processing
- Language detection and processing

## Implementation

### Setting up OpenAI Whisper

```python
import openai
import speech_recognition as sr
import rospy
from std_msgs.msg import String

class VoiceProcessor:
    def __init__(self):
        # Initialize OpenAI API
        openai.api_key = rospy.get_param('~openai_api_key')

        # Initialize speech recognizer
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()

        # Set up ROS publisher for processed commands
        self.command_pub = rospy.Publisher('/vla/command_input', String, queue_size=10)

        # Adjust for ambient noise
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source)

    def process_voice_command(self):
        try:
            # Listen for audio input
            with self.microphone as source:
                print("Listening for voice command...")
                audio = self.recognizer.listen(source, timeout=5.0)

            # Use Whisper for speech-to-text
            response = openai.Audio.transcribe(
                model="whisper-1",
                file=audio
            )

            command_text = response['text']
            confidence = response.get('confidence', 1.0)

            # Validate and publish command
            if self.validate_command(command_text, confidence):
                self.command_pub.publish(command_text)
                return command_text
            else:
                rospy.logwarn("Command did not meet validation criteria")
                return None

        except sr.WaitTimeoutError:
            rospy.logwarn("No speech detected within timeout period")
            return None
        except Exception as e:
            rospy.logerr(f"Error processing voice command: {e}")
            return None

    def validate_command(self, command_text, confidence):
        """Validate that the command meets accuracy and format requirements"""
        # Check confidence threshold
        if confidence < 0.8:
            return False

        # Check for supported command patterns
        supported_patterns = [
            "go to", "move", "navigate", "pick up", "grasp",
            "bring", "find", "look for", "turn", "stop"
        ]

        return any(pattern in command_text.lower() for pattern in supported_patterns)
```

### Real-time Voice Processing

For real-time applications, implement a continuous listening loop:

```python
def continuous_listening(self):
    """Continuously listen for voice commands"""
    while not rospy.is_shutdown():
        command = self.process_voice_command()
        if command:
            rospy.loginfo(f"Processed command: {command}")
        rospy.sleep(0.1)  # Small delay to prevent excessive CPU usage
```

## Integration with ROS 2

The voice processing component integrates with ROS 2 through:

- Publisher: `/vla/command_input` - Publishes processed text commands
- Subscriber: `/vla/voice_status` - Receives system status updates
- Service: `/vla/process_voice` - Synchronous voice processing requests

## Best Practices

### Accuracy Optimization

1. **Environmental Considerations**:
   - Use in quiet environments when possible
   - Position microphone appropriately for clear audio capture
   - Implement noise reduction algorithms

2. **Command Structure**:
   - Use clear, unambiguous language
   - Speak at normal volume and pace
   - Use supported command vocabulary

### Error Handling

Implement robust error handling for:

- Network connectivity issues
- Audio input failures
- Recognition errors
- Invalid command formats

## Testing

### Unit Tests

```python
import unittest
from unittest.mock import Mock, patch

class TestVoiceProcessor(unittest.TestCase):
    def setUp(self):
        self.processor = VoiceProcessor()
        self.processor.command_pub = Mock()

    def test_command_validation(self):
        # Test valid command
        result = self.processor.validate_command("go to kitchen", 0.9)
        self.assertTrue(result)

        # Test low confidence command
        result = self.processor.validate_command("move forward", 0.5)
        self.assertFalse(result)

    @patch('openai.Audio.transcribe')
    def test_process_voice_command(self, mock_transcribe):
        mock_transcribe.return_value = {'text': 'move forward', 'confidence': 0.95}
        # Test successful command processing
        result = self.processor.process_voice_command()
        # This would require mocking the audio input as well
```

## Troubleshooting

### Common Issues

1. **Low Recognition Accuracy**:
   - Check microphone quality and positioning
   - Verify OpenAI API key and connectivity
   - Consider using different Whisper model variants

2. **High Latency**:
   - Optimize network connectivity to OpenAI API
   - Consider using local Whisper models for faster processing
   - Adjust timeout values appropriately

3. **Command Misinterpretation**:
   - Expand supported command vocabulary
   - Implement command confirmation mechanisms
   - Add context awareness to disambiguate commands

## Next Steps

After implementing the voice-to-action component, proceed to the cognitive planning chapter to learn how to translate these voice commands into executable robot actions.
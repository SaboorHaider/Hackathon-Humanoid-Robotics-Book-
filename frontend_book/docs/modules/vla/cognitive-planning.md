---
sidebar_position: 3
---

# Cognitive Planning: LLM-Based Action Sequencing

## Overview

The Cognitive Planning component serves as the intelligence layer of the Vision-Language-Action system. It uses Large Language Models (LLMs) to translate high-level voice commands into sequences of low-level ROS 2 actions that the humanoid robot can execute. This chapter covers the implementation of cognitive planning systems that determine appropriate action sequences for user requests.

## Key Concepts

### Natural Language Understanding

The cognitive planning system must interpret user intent from voice commands and break down complex requests into executable steps. For example, the command "Go to the kitchen and bring me the red cup" must be decomposed into:
1. Navigate to kitchen location
2. Identify red cup in environment
3. Approach the cup
4. Grasp the cup
5. Navigate back to user
6. Release the cup

### Action Sequence Generation

The system generates ordered sequences of actions that consider:
- Robot kinematic constraints
- Environmental obstacles
- Object affordances
- Task dependencies

## Implementation

### LLM Integration for Planning

```python
import openai
import rospy
from vla_msgs.msg import ActionSequence, Action
from geometry_msgs.msg import Pose

class CognitivePlanner:
    def __init__(self):
        self.openai_client = openai.OpenAI(api_key=rospy.get_param('~openai_api_key'))

        # Subscribe to command input
        self.command_sub = rospy.Subscriber('/vla/command_input', String, self.plan_callback)

        # Publisher for action sequences
        self.sequence_pub = rospy.Publisher('/vla/action_sequence', ActionSequence, queue_size=10)

    def plan_callback(self, command_msg):
        """Process incoming command and generate action sequence"""
        command_text = command_msg.data
        action_sequence = self.generate_action_sequence(command_text)

        if action_sequence:
            self.sequence_pub.publish(action_sequence)

    def generate_action_sequence(self, command_text):
        """Generate action sequence using LLM"""
        try:
            # Define the planning prompt
            prompt = self.create_planning_prompt(command_text)

            response = self.openai_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": self.get_system_prompt()},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=1000,
                response_format={"type": "json_object"}
            )

            # Parse the LLM response
            plan_data = eval(response.choices[0].message.content)

            # Convert to ROS message
            return self.convert_to_action_sequence(plan_data)

        except Exception as e:
            rospy.logerr(f"Error generating action sequence: {e}")
            return None

    def create_planning_prompt(self, command_text):
        """Create a structured prompt for the LLM"""
        return f"""
        Given the following voice command: "{command_text}"

        Generate a sequence of actions for a humanoid robot. The robot has the following capabilities:
        - Navigation: Move to specific locations
        - Object recognition: Identify and locate objects
        - Manipulation: Grasp and release objects
        - Environmental sensing: Detect obstacles and free space

        Return a JSON object with the following structure:
        {{
            "actions": [
                {{
                    "type": "navigate|recognize_object|manipulate|wait",
                    "parameters": {{
                        "target_location": {{"x": float, "y": float, "z": float}},
                        "target_object": "string",
                        "action_type": "grasp|release|approach"
                    }},
                    "description": "string"
                }}
            ],
            "estimated_duration": "integer seconds"
        }}

        Ensure the sequence is logically ordered and accounts for dependencies between actions.
        """

    def get_system_prompt(self):
        """System prompt defining the cognitive planner's behavior"""
        return """
        You are a cognitive planning system for a humanoid robot. Your role is to decompose high-level human commands
        into sequences of low-level robotic actions. Consider the following constraints:

        1. Action dependencies: Some actions must complete before others can begin
        2. Robot capabilities: The robot can navigate, recognize objects, and manipulate items
        3. Environmental constraints: Consider obstacles and available space
        4. Safety: Ensure actions are safe and feasible for the robot

        Always return valid JSON with the specified structure.
        """

    def convert_to_action_sequence(self, plan_data):
        """Convert LLM response to ROS ActionSequence message"""
        sequence = ActionSequence()
        sequence.sequence_id = rospy.get_param('robot_name', 'default') + '_' + str(rospy.Time.now().to_sec())
        sequence.estimated_duration = plan_data.get('estimated_duration', 0)

        for i, action_data in enumerate(plan_data.get('actions', [])):
            action = Action()
            action.id = f"action_{i}"
            action.type = action_data['type']
            action.order = i
            action.timeout = 30  # Default timeout

            # Set parameters based on action type
            if 'parameters' in action_data:
                params = action_data['parameters']
                if 'target_location' in params:
                    pose = Pose()
                    pose.position.x = params['target_location']['x']
                    pose.position.y = params['target_location']['y']
                    pose.position.z = params['target_location']['z']
                    action.parameters['target_pose'] = pose
                if 'target_object' in params:
                    action.parameters['target_object'] = params['target_object']
                if 'action_type' in params:
                    action.parameters['action_type'] = params['action_type']

            sequence.actions.append(action)

        return sequence
```

### Action Validation and Feasibility

```python
def validate_action_sequence(self, sequence):
    """Validate that the action sequence is feasible"""
    for action in sequence.actions:
        if action.type == "navigate":
            # Check if target location is reachable
            if not self.is_location_reachable(action.parameters.get('target_pose')):
                return False, "Navigation target not reachable"
        elif action.type == "manipulate":
            # Check if target object is manipulable
            if not self.is_object_manipulable(action.parameters.get('target_object')):
                return False, "Target object not manipulable"

    return True, "Valid sequence"
```

## Integration with ROS 2

The cognitive planning component integrates with ROS 2 through:

- Subscriber: `/vla/command_input` - Receives text commands from voice processing
- Publisher: `/vla/action_sequence` - Publishes generated action sequences
- Service: `/vla/generate_plan` - Synchronous planning requests
- Action Server: `/vla/execute_sequence` - Coordinates execution of action sequences

## Advanced Planning Concepts

### Context Awareness

Implement context-aware planning by considering:

- Current robot state and location
- Previously executed actions
- Environmental context and object relationships
- User preferences and history

### Multi-Step Task Planning

For complex tasks, implement hierarchical planning:

1. **High-level planning**: Break down complex commands into sub-tasks
2. **Mid-level planning**: Plan each sub-task with specific actions
3. **Low-level execution**: Execute individual actions with ROS 2

### Error Recovery

Plan for potential failures by including:

- Alternative action sequences
- Recovery procedures
- Graceful degradation strategies
- User feedback mechanisms

## Best Practices

### LLM Prompt Engineering

1. **Structured Output**: Use JSON format requests for consistent parsing
2. **Context Provision**: Include robot capabilities and environmental constraints
3. **Temperature Control**: Use lower temperatures (0.1-0.3) for consistent planning
4. **Validation**: Always validate LLM output before execution

### Safety Considerations

1. **Action Validation**: Verify all actions are safe before execution
2. **Constraint Checking**: Ensure actions respect robot and environment constraints
3. **Monitoring**: Continuously monitor execution and intervene if needed
4. **Fallback Plans**: Have safe fallback actions for unexpected situations

## Testing

### Unit Tests

```python
import unittest
from unittest.mock import Mock, patch

class TestCognitivePlanner(unittest.TestCase):
    def setUp(self):
        self.planner = CognitivePlanner()
        self.planner.sequence_pub = Mock()

    @patch('openai.OpenAI.chat.completions.create')
    def test_simple_navigation(self, mock_completion):
        # Mock LLM response
        mock_completion.return_value.choices[0].message.content = '''
        {
            "actions": [
                {
                    "type": "navigate",
                    "parameters": {
                        "target_location": {"x": 1.0, "y": 2.0, "z": 0.0}
                    },
                    "description": "Move to target location"
                }
            ],
            "estimated_duration": 30
        }
        '''

        sequence = self.planner.generate_action_sequence("Go to the kitchen")
        self.assertIsNotNone(sequence)
        self.assertEqual(len(sequence.actions), 1)
        self.assertEqual(sequence.actions[0].type, "navigate")

    def test_action_validation(self):
        # Create a mock sequence
        sequence = ActionSequence()
        # Add tests for sequence validation
```

## Troubleshooting

### Common Issues

1. **Inconsistent Planning**: LLM may generate different plans for similar commands
   - Solution: Improve prompt engineering and use consistent examples

2. **Invalid Action Sequences**: Generated actions may not be executable
   - Solution: Implement robust validation and error handling

3. **Planning Timeouts**: LLM calls may take too long
   - Solution: Implement caching and local planning for common commands

## Next Steps

After implementing the cognitive planning component, proceed to the capstone project chapter to integrate all components into a complete autonomous humanoid system.
# VLA System API Contract

**Feature**: 3-vla-module
**Date**: 2025-12-17
**Status**: Draft

## Overview

This document defines the API contracts for the Vision-Language-Action (VLA) system, including REST endpoints and ROS 2 interfaces for voice processing, cognitive planning, and action execution.

## Voice Processing Service

### REST API

#### POST /api/v1/voice/process
Process voice command and return action sequence

**Request**:
```json
{
  "audio_data": "base64_encoded_audio",
  "user_id": "string",
  "language": "en"
}
```

**Response**:
```json
{
  "command_id": "string",
  "transcribed_text": "string",
  "confidence": 0.95,
  "action_sequence": {
    "id": "string",
    "actions": [
      {
        "id": "string",
        "type": "navigate|recognize_object|manipulate|wait",
        "parameters": {},
        "order": 0
      }
    ],
    "estimated_duration": 120
  }
}
```

**Status Codes**:
- 200: Success
- 400: Invalid audio data
- 422: Unprocessable command
- 500: Processing error

#### GET /api/v1/voice/status/{command_id}
Get status of voice command processing

**Response**:
```json
{
  "command_id": "string",
  "status": "received|processing|planned|executing|completed|failed",
  "progress": 0.5,
  "current_action": "string",
  "timestamp": "2025-12-17T10:30:00Z"
}
```

## Cognitive Planning Service

### REST API

#### POST /api/v1/planning/generate
Generate action sequence from text command

**Request**:
```json
{
  "command_text": "string",
  "user_context": {},
  "robot_capabilities": ["navigate", "manipulate", "recognize"]
}
```

**Response**:
```json
{
  "sequence_id": "string",
  "actions": [
    {
      "id": "string",
      "type": "navigate|recognize_object|manipulate|wait|custom",
      "parameters": {
        "target_location": {"x": 0.0, "y": 0.0, "z": 0.0},
        "target_object": "string"
      },
      "timeout": 30
    }
  ],
  "estimated_duration": 120,
  "confidence": 0.95
}
```

## ROS 2 Interfaces

### Topics

#### /vla/command_input (std_msgs/String)
Input topic for text commands (alternative to voice input)

**Message**:
```
data: string  # The command text
```

#### /vla/action_sequence (vla_msgs/ActionSequence)
Output topic for generated action sequences

**Message**:
```
string sequence_id
vla_msgs/Action[] actions
int32 estimated_duration
string status
```

#### /vla/status (vla_msgs/VLAStatus)
Status updates for the VLA system

**Message**:
```
string command_id
string status  # idle, processing, executing, completed, failed
float32 progress
string current_action
builtin_interfaces/Time timestamp
```

### Services

#### /vla/process_voice_command (vla_srvs/ProcessVoice)
Process a voice command synchronously

**Request**:
```
string audio_data
string user_id
string language
```

**Response**:
```
bool success
string command_id
string error_message
vla_msgs/ActionSequence action_sequence
```

#### /vla/execute_sequence (vla_srvs/ExecuteSequence)
Execute an action sequence

**Request**:
```
string sequence_id
vla_msgs/ActionSequence sequence
```

**Response**:
```
bool success
string error_message
builtin_interfaces/Time estimated_completion
```

### Actions

#### /vla/navigation_action (nav2_msgs/NavigateToPose)
For navigation tasks within action sequences

**Goal**:
```
geometry_msgs/PoseStamped pose
```

**Result**:
```
int8 status
string message
```

#### /vla/manipulation_action (vla_actions/ManipulateObject)
For manipulation tasks within action sequences

**Goal**:
```
string object_id
geometry_msgs/Pose target_pose
string manipulation_type  # pick, place, grasp
```

**Result**:
```
bool success
string error_message
```

## Validation Rules

### Request Validation
- All string fields must be non-empty
- Numeric fields must be within valid ranges
- Timestamps must be in ISO 8601 format
- Audio data must be base64 encoded

### Response Validation
- Status fields must be one of the defined enum values
- Confidence scores must be between 0.0 and 1.0
- Action sequences must have valid action types
- Required fields must not be null

## Error Handling

### Standard Error Response
```json
{
  "error": {
    "code": "string",
    "message": "string",
    "details": {}
  }
}
```

### Common Error Codes
- `VOICE_PROCESSING_ERROR`: Failed to process voice input
- `PLANNING_ERROR`: Failed to generate action sequence
- `ROBOT_UNAVAILABLE`: Robot is not ready to execute commands
- `INVALID_COMMAND`: Command could not be understood
- `EXECUTION_TIMEOUT`: Action sequence timed out
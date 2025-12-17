# Code Snippet Standards for Digital Twin Documentation

## General Standards

### Markdown Code Block Format
- Use appropriate language identifiers (xml, bash, python, etc.)
- Keep examples concise but complete
- Include comments explaining key parts
- Use realistic variable names that match context

### Example Structure
````markdown
```language
# Brief description of what this code does
code example here
# Additional explanation if needed
```
````

## Language-Specific Standards

### XML/URDF Code Snippets
```xml
<!-- Description of what this configuration does -->
<robot name="robot_name">
  <!-- Key configuration elements -->
  <link name="link_name">
    <visual>
      <geometry>
        <box size="0.1 0.1 0.1"/>
      </geometry>
    </visual>
  </link>
</robot>
```

### Bash/Command Line Examples
```bash
# Brief description of the command
# Command with realistic parameters
gz sim -r -v 1 empty.sdf  # Launch Gazebo with empty world
```

### C++ Code for Gazebo Plugins
```cpp
// Brief description of the functionality
#include <gazebo/gazebo.hh>

namespace gazebo
{
  class MyModelPlugin : public ModelPlugin
  {
    public: void Load(physics::ModelPtr _model, sdf::ElementPtr _sdf)
    {
      // Implementation here
    }
  };
}
```

### C# Code for Unity
```csharp
// Brief description of the functionality
using UnityEngine;

public class RobotController : MonoBehaviour
{
    // Key implementation details
    void Start()
    {
        // Initialization code
    }
}
```

## Quality Requirements

### Each Code Snippet Must:
1. Have a clear, descriptive comment at the top
2. Be testable in the context described
3. Use realistic values and parameters
4. Include error handling where appropriate
5. Be properly formatted with syntax highlighting

### Documentation Standards
- Brief explanation before each code block
- Inline comments for complex parts
- Expected output or behavior description when relevant
- Links to relevant documentation if needed

## Example Code Snippet Template
```language
# [Brief description of what this code accomplishes]
# [Additional context if needed]
code implementation here
# [Expected outcome or important notes]
```
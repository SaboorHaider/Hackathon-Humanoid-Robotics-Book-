# Digital Twin Integration Architecture

```mermaid
graph TB
    subgraph "Digital Twin System Architecture"
        A["Humanoid Robot Model"] --> B["Gazebo Physics Engine"]
        A --> C["Unity Visualization Engine"]

        B --> D["Physics Simulation"]
        B --> E["Sensor Simulation"]

        C --> F["High-Fidelity Rendering"]
        C --> G["HRI Visualization"]

        D --> H["ROS 2 Communication"]
        E --> H
        F --> H
        G --> H

        H --> I["Data Processing & Control"]
        I --> J["Perception Algorithms"]
        I --> K["Navigation Algorithms"]
        I --> L["Control Systems"]

        J --> M["SLAM & Mapping"]
        K --> M
        L --> M
    end

    subgraph "Simulation Workflow"
        N["Environment Setup"] --> O["Robot Configuration"]
        O --> P["Sensor Placement"]
        P --> Q["Physics Validation"]
        Q --> R["Visualization Setup"]
        R --> S["Integration Testing"]
    end

    A -.-> N
    M -.-> S

    style A fill:#e1f5fe
    style H fill:#f3e5f5
    style M fill:#e8f5e8
```

This diagram shows the complete digital twin architecture for humanoid robotics, integrating physics simulation, visualization, sensor simulation, and control systems.
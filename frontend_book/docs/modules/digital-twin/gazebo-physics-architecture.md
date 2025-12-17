# Gazebo Physics Architecture Diagram

```mermaid
graph TB
    subgraph "Gazebo Simulation Environment"
        A["World Definition (SDF)"] --> B["Physics Engine (ODE/Bullet/DART)"]
        B --> C["Collision Detection System"]
        B --> D["Gravity & Force Simulation"]
        B --> E["Joint Constraint Solver"]

        C --> F["Contact Processing"]
        D --> F
        E --> F

        F --> G["State Update"]
        G --> H["Visualization Update"]
    end

    subgraph "Robot Model Components"
        I["URDF/Xacro Model"] --> J["Inertial Properties"]
        I --> K["Collision Geometries"]
        I --> L["Visual Geometries"]

        J --> B
        K --> C
        L --> H
    end

    subgraph "Output Systems"
        G --> M["ROS 2 Bridge"]
        H --> N["Sensor Data Generation"]
        M --> O["Control Interface"]
        N --> O
    end

    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style O fill:#e8f5e8
```

This diagram illustrates the key components of the Gazebo physics simulation system for humanoid robotics, showing how world definitions, physics engines, collision detection, and robot models interact to create realistic simulation environments.
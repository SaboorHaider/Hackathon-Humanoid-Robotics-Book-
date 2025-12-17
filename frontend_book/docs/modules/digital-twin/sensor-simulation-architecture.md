# Sensor Simulation Architecture

```mermaid
graph TB
    subgraph "Digital Twin Sensor System"
        A["Robot with Sensors"] --> B["Physics Simulation (Gazebo)"]
        B --> C["Sensor Data Generation"]

        C --> D["LiDAR Simulation"]
        C --> E["Camera Simulation"]
        C --> F["IMU Simulation"]

        D --> G["ROS 2 Transport"]
        E --> G
        F --> G

        G --> H["Unity Visualization"]
        G --> I["Processing Nodes"]
        G --> J["Data Logging"]
    end

    subgraph "LiDAR Simulation Pipeline"
        K["Ray Tracing Engine"] --> L["Range Calculation"]
        L --> M["Noise Modeling"]
        M --> N["LaserScan Output"]
    end

    subgraph "Camera Simulation Pipeline"
        O["Ray Tracing Engine"] --> P["Depth Calculation"]
        P --> Q["Color Processing"]
        Q --> R["Image Output"]
        P --> S["Point Cloud Generation"]
    end

    subgraph "IMU Simulation Pipeline"
        T["Inertial Calculation"] --> U["Noise Modeling"]
        U --> V["Bias Modeling"]
        V --> W["IMU Output"]
    end

    D --> K
    E --> O
    F --> T
    N --> G
    R --> G
    S --> G
    W --> G

    style A fill:#e1f5fe
    style C fill:#f3e5f5
    style G fill:#e8f5e8
```

This diagram illustrates the sensor simulation architecture in the digital twin system, showing how different sensor types (LiDAR, camera, IMU) are simulated and integrated with the physics engine and visualization systems.
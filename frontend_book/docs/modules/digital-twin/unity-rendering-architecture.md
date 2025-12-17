# Unity Rendering Architecture for Robotics

```mermaid
graph TB
    subgraph "Unity Rendering System"
        A["Scene Graph"] --> B["Culling System"]
        B --> C["Rendering Pipeline (URP/HDRP)"]
        C --> D["Lighting & Shadows"]
        C --> E["Materials & Shaders"]
        C --> F["Post-Processing"]

        D --> G["Robot Visualization"]
        E --> G
        F --> G
    end

    subgraph "Robot Model Components"
        H["URDF Importer"] --> I["Mesh Geometry"]
        J["Material Properties"] --> E
        K["Animation Controller"] --> L["Skeleton/Rigging"]

        I --> G
        L --> G
    end

    subgraph "HRI Interface"
        M["UI Canvas"] --> N["Status Indicators"]
        O["Control Panels"] --> P["Interaction Manager"]
        Q["Sensor Visualization"] --> R["Data Overlay"]

        N --> G
        P --> G
        R --> G
    end

    subgraph "ROS Integration"
        S["ROS# Bridge"] --> T["State Publisher"]
        T --> U["Sensor Subscriber"]
        U --> V["Data Processing"]

        V --> G
    end

    style A fill:#e1f5fe
    style G fill:#f3e5f5
    style N fill:#e8f5e8
```

This diagram illustrates the Unity rendering architecture for robotics applications, showing how scene management, rendering pipeline, robot models, HRI interfaces, and ROS integration work together to create high-fidelity visualizations for humanoid robots.
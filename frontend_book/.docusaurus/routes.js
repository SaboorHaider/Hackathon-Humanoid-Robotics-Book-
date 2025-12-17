import React from 'react';
import ComponentCreator from '@docusaurus/ComponentCreator';

export default [
  {
    path: '/humanoid-book/search',
    component: ComponentCreator('/humanoid-book/search', 'f35'),
    exact: true
  },
  {
    path: '/humanoid-book/docs',
    component: ComponentCreator('/humanoid-book/docs', '062'),
    routes: [
      {
        path: '/humanoid-book/docs',
        component: ComponentCreator('/humanoid-book/docs', 'ee8'),
        routes: [
          {
            path: '/humanoid-book/docs',
            component: ComponentCreator('/humanoid-book/docs', 'dc4'),
            routes: [
              {
                path: '/humanoid-book/docs/intro',
                component: ComponentCreator('/humanoid-book/docs/intro', 'e5a'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/humanoid-book/docs/modules/ai-robot-brain/intro',
                component: ComponentCreator('/humanoid-book/docs/modules/ai-robot-brain/intro', '40c'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/humanoid-book/docs/modules/ai-robot-brain/isaac-ros-vslam-navigation',
                component: ComponentCreator('/humanoid-book/docs/modules/ai-robot-brain/isaac-ros-vslam-navigation', '9a3'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/humanoid-book/docs/modules/ai-robot-brain/isaac-sim-photorealistic-simulation',
                component: ComponentCreator('/humanoid-book/docs/modules/ai-robot-brain/isaac-sim-photorealistic-simulation', '2fd'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/humanoid-book/docs/modules/ai-robot-brain/module-summary',
                component: ComponentCreator('/humanoid-book/docs/modules/ai-robot-brain/module-summary', '689'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/humanoid-book/docs/modules/ai-robot-brain/nav2-path-planning-bipedal',
                component: ComponentCreator('/humanoid-book/docs/modules/ai-robot-brain/nav2-path-planning-bipedal', 'e5f'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/humanoid-book/docs/modules/digital-twin/digital-twin-integration',
                component: ComponentCreator('/humanoid-book/docs/modules/digital-twin/digital-twin-integration', '5f4'),
                exact: true
              },
              {
                path: '/humanoid-book/docs/modules/digital-twin/gazebo-physics-architecture',
                component: ComponentCreator('/humanoid-book/docs/modules/digital-twin/gazebo-physics-architecture', 'c88'),
                exact: true
              },
              {
                path: '/humanoid-book/docs/modules/digital-twin/gazebo-simulation',
                component: ComponentCreator('/humanoid-book/docs/modules/digital-twin/gazebo-simulation', '7e6'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/humanoid-book/docs/modules/digital-twin/intro',
                component: ComponentCreator('/humanoid-book/docs/modules/digital-twin/intro', 'b73'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/humanoid-book/docs/modules/digital-twin/sensor-simulation',
                component: ComponentCreator('/humanoid-book/docs/modules/digital-twin/sensor-simulation', 'fe5'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/humanoid-book/docs/modules/digital-twin/sensor-simulation-architecture',
                component: ComponentCreator('/humanoid-book/docs/modules/digital-twin/sensor-simulation-architecture', '677'),
                exact: true
              },
              {
                path: '/humanoid-book/docs/modules/digital-twin/unity-environment',
                component: ComponentCreator('/humanoid-book/docs/modules/digital-twin/unity-environment', '095'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/humanoid-book/docs/modules/digital-twin/unity-rendering-architecture',
                component: ComponentCreator('/humanoid-book/docs/modules/digital-twin/unity-rendering-architecture', 'd5b'),
                exact: true
              },
              {
                path: '/humanoid-book/docs/modules/ros2-middleware/glossary',
                component: ComponentCreator('/humanoid-book/docs/modules/ros2-middleware/glossary', '9f6'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/humanoid-book/docs/modules/ros2-middleware/intro-to-ros2',
                component: ComponentCreator('/humanoid-book/docs/modules/ros2-middleware/intro-to-ros2', '0a4'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/humanoid-book/docs/modules/ros2-middleware/purpose-of-ros2-in-physical-ai',
                component: ComponentCreator('/humanoid-book/docs/modules/ros2-middleware/purpose-of-ros2-in-physical-ai', 'f06'),
                exact: true
              },
              {
                path: '/humanoid-book/docs/modules/ros2-middleware/python-ros-controllers',
                component: ComponentCreator('/humanoid-book/docs/modules/ros2-middleware/python-ros-controllers', '180'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/humanoid-book/docs/modules/ros2-middleware/ros2-middleware-summary',
                component: ComponentCreator('/humanoid-book/docs/modules/ros2-middleware/ros2-middleware-summary', '259'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/humanoid-book/docs/modules/ros2-middleware/urdf-humanoid-models',
                component: ComponentCreator('/humanoid-book/docs/modules/ros2-middleware/urdf-humanoid-models', '6be'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/humanoid-book/docs/modules/vla/capstone-project',
                component: ComponentCreator('/humanoid-book/docs/modules/vla/capstone-project', '41d'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/humanoid-book/docs/modules/vla/cognitive-planning',
                component: ComponentCreator('/humanoid-book/docs/modules/vla/cognitive-planning', 'c69'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/humanoid-book/docs/modules/vla/intro',
                component: ComponentCreator('/humanoid-book/docs/modules/vla/intro', '992'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/humanoid-book/docs/modules/vla/module-summary',
                component: ComponentCreator('/humanoid-book/docs/modules/vla/module-summary', 'f47'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/humanoid-book/docs/modules/vla/voice-to-action',
                component: ComponentCreator('/humanoid-book/docs/modules/vla/voice-to-action', '101'),
                exact: true,
                sidebar: "tutorialSidebar"
              }
            ]
          }
        ]
      }
    ]
  },
  {
    path: '/humanoid-book/',
    component: ComponentCreator('/humanoid-book/', '2af'),
    exact: true
  },
  {
    path: '*',
    component: ComponentCreator('*'),
  },
];

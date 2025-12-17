// @ts-check

/** @type {import('@docusaurus/plugin-content-docs').SidebarsConfig} */
const sidebars = {
  tutorialSidebar: [
    {
      type: 'category',
      label: 'Getting Started',
      items: ['intro'],
    },
    {
      type: 'category',
      label: 'Modules',
      items: [
        {
          type: 'category',
          label: 'Module 1: The Robotic Nervous System (ROS 2)',
          items: [
            'modules/ros2-middleware/intro-to-ros2',
            'modules/ros2-middleware/python-ros-controllers',
            'modules/ros2-middleware/urdf-humanoid-models',
            'modules/ros2-middleware/glossary',
            'modules/ros2-middleware/ros2-middleware-summary'
          ],
        },
        {
          type: 'category',
          label: 'Module 2: The Digital Twin (Gazebo & Unity)',
          items: [
            'modules/digital-twin/intro',
            'modules/digital-twin/gazebo-simulation',
            'modules/digital-twin/unity-environment',
            'modules/digital-twin/sensor-simulation'
          ],
        },
        {
          type: 'category',
          label: 'Module 3: The AI-Robot Brain (NVIDIA Isaac™)',
          items: [
            'modules/ai-robot-brain/intro',
            'modules/ai-robot-brain/isaac-sim-photorealistic-simulation',
            'modules/ai-robot-brain/isaac-ros-vslam-navigation',
            'modules/ai-robot-brain/nav2-path-planning-bipedal',
            'modules/ai-robot-brain/module-summary'
          ],
        },
        {
          type: 'category',
          label: 'Module 4: Vision-Language-Action (VLA)',
          items: [
            'modules/vla/intro',
            'modules/vla/voice-to-action',
            'modules/vla/cognitive-planning',
            'modules/vla/capstone-project',
            'modules/vla/module-summary'
          ],
        },
      ],
    },
  ],
};

module.exports = sidebars;
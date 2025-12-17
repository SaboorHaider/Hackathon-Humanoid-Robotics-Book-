# Quickstart: ROS 2 Middleware Module

## Prerequisites

Before starting with this module, ensure you have:

1. **Node.js** (version 18 or higher)
2. **Docusaurus** installed globally or available in your project
3. **Basic understanding** of robotics concepts (helpful but not required)
4. **Python** (version 3.8 or higher) for ROS 2 examples

## Setup Docusaurus Project

1. **Initialize a new Docusaurus project** (if you don't have one):
   ```bash
   npx create-docusaurus@latest my-website classic
   cd my-website
   ```

2. **Install additional dependencies** (if needed):
   ```bash
   npm install
   ```

3. **Create the module directory structure**:
   ```bash
   mkdir -p docs/modules/001-ros2-middleware
   ```

## Module Content Structure

The ROS 2 Middleware module consists of three main chapters:

### Chapter 1: Introduction to ROS 2 & Robotic Middleware
- Purpose of ROS 2 in Physical AI
- Nodes, Topics, and Services overview
- How middleware enables robot intelligence

### Chapter 2: Python Agents & ROS Controllers (rclpy)
- Connecting AI agents to ROS 2
- Writing Python scripts for robot control
- Examples of command execution and sensor feedback

### Chapter 3: Humanoid Robot Description & URDF
- Understanding URDF for humanoid modeling
- Defining joints, links, and sensors
- Integrating URDF with ROS 2 nodes

## Adding Content Files

1. **Create the chapter markdown files**:
   ```bash
   touch docs/modules/001-ros2-middleware/intro-to-ros2.md
   touch docs/modules/001-ros2-middleware/python-ros-controllers.md
   touch docs/modules/001-ros2-middleware/urdf-humanoid-models.md
   ```

2. **Register the module in sidebar configuration**:
   - Update `sidebars.js` to include the new module
   - Add navigation links for all three chapters

## Running the Documentation Site

1. **Start the development server**:
   ```bash
   npm start
   ```

2. **View the module** at `http://localhost:3000/docs/modules/001-ros2-middleware/intro-to-ros2`

## Configuration

Update your `docusaurus.config.js` to include:
- Proper documentation plugin configuration
- Custom sidebar for the ROS 2 module
- Any additional plugins needed for code examples or interactive content

## Next Steps

After completing the quickstart setup:
1. Fill in the content for each chapter with educational material
2. Add practical examples and code snippets
3. Test all examples to ensure they work as expected
4. Review the content for clarity and educational value
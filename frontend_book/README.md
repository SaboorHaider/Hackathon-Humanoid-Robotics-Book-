# Humanoid Robotics Book - Frontend

This directory contains the frontend implementation of the Humanoid Robotics Book using Docusaurus. The site provides comprehensive educational content about ROS 2, Physical AI, and humanoid robot development.

## Prerequisites

- Node.js (version 18 or higher)
- npm or yarn package manager

## Getting Started

1. Install dependencies:
```bash
npm install
```

2. Start the development server:
```bash
npm start
```

This will start a local development server and open the site in your default browser at `http://localhost:3000`.

## Project Structure

- `docs/` - Contains all documentation content
  - `modules/001-ros2-middleware/` - Content for Module 1: The Robotic Nervous System (ROS 2)
- `src/` - Custom source files
  - `css/custom.css` - Custom styles
- `static/` - Static assets like images
- `docusaurus.config.js` - Main Docusaurus configuration
- `sidebars.js` - Navigation sidebar configuration

## Available Scripts

- `npm start` - Starts the development server
- `npm build` - Builds the static site for production
- `npm serve` - Serves the built site locally for testing
- `npm deploy` - Deploys the site to GitHub Pages (if configured)

## Module 1: The Robotic Nervous System (ROS 2)

This module covers:

1. Introduction to ROS 2 & Robotic Middleware
2. Python Agents & ROS Controllers (rclpy)
3. Humanoid Robot Description & URDF
4. Glossary of ROS 2 Terms
5. Summary and Next Steps

## Contributing

To add new content or make improvements:

1. Create or edit markdown files in the `docs/` directory
2. Update `sidebars.js` if adding new pages
3. Test changes locally using `npm start`
4. Submit a pull request with your changes

## Deployment

The site can be deployed to various platforms:

- GitHub Pages
- Netlify
- Vercel
- Any static hosting service

For GitHub Pages deployment, update the `organizationName`, `projectName`, and `baseUrl` in `docusaurus.config.js` and run `npm deploy`.

## Learn More

- [Docusaurus Documentation](https://docusaurus.io/docs)
- [ROS 2 Documentation](https://docs.ros.org/)
- [Humanoid Robotics Resources](https://www.ros.org/)
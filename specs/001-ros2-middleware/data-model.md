# Data Model: ROS 2 Middleware Module

## Documentation Structure

### Module Entity
- **Name**: ROS 2 Middleware Module
- **Description**: Educational module covering ROS 2 fundamentals, AI agent integration, and humanoid robot modeling
- **Fields**:
  - moduleId: string (unique identifier for the module)
  - title: string (display title of the module)
  - description: string (brief description of the module)
  - chapters: array of Chapter entities
  - targetAudience: string (students and developers learning Physical AI & Humanoid Robotics)
  - prerequisites: array of string (required knowledge areas)

### Chapter Entity
- **Name**: Chapter
- **Description**: Individual sections within the ROS 2 Middleware module
- **Fields**:
  - chapterId: string (unique identifier for the chapter)
  - title: string (display title of the chapter)
  - contentPath: string (path to the markdown file)
  - order: integer (sequence order within the module)
  - objectives: array of string (learning objectives)
  - examples: array of Example entities
- **Relationships**: Belongs to one Module

### Example Entity
- **Name**: Example
- **Description**: Practical code examples within chapters
- **Fields**:
  - exampleId: string (unique identifier for the example)
  - title: string (brief title of the example)
  - code: string (the actual code content)
  - description: string (explanation of what the example demonstrates)
  - language: string (programming language, e.g., Python)
- **Relationships**: Belongs to one Chapter

## Navigation Structure

### Sidebar Configuration
- **Name**: Sidebar
- **Description**: Navigation structure for the documentation site
- **Fields**:
  - categories: array of Category entities
  - moduleLinks: array of links to individual modules
  - currentPage: string (currently viewed page)

### Category Entity
- **Name**: Category
- **Description**: Grouping of related documentation pages
- **Fields**:
  - categoryId: string (unique identifier)
  - label: string (display name for the category)
  - items: array of page links or subcategories
- **Relationships**: Contains multiple Page/Chapter entities

## Validation Rules

1. Each module must have a unique moduleId
2. Each chapter must have a unique chapterId within its module
3. Each example must have a valid contentPath that corresponds to an actual file
4. Chapter order values must be sequential without gaps
5. All referenced content files must exist in the filesystem
6. Module titles and chapter titles must not exceed 100 characters
7. Each module must contain at least one chapter
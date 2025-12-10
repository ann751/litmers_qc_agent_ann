---
description: Auto-generate PRD from Figma file
---

# /generate-prd

Analyzes design files using Figma MCP and automatically generates a PRD (Product Requirements Document).

## Usage
```
/generate-prd [project-name]
```

## Prerequisites
- Figma MCP must be connected
- The relevant project file must be open in Figma

## Execution Steps

### 1. Verify Project
- Check existence of `qa-projects/[project-name]/` folder
- If not found, guide to run `/init-project` first

### 2. Analyze Figma File
Request Figma URL from user, then use Figma MCP to:
```
1. mcp_Figma_get_metadata - Understand overall document structure and node info
   (Requires nodeId, fileKey - extract from URL)
2. mcp_Figma_get_design_context - Get UI code and detailed design info
3. mcp_Figma_get_screenshot - Capture screenshots for visual reference
```

> **URL Format**: `https://figma.com/design/:fileKey/:fileName?node-id=1-2`
> - fileKey: `:fileKey` part of URL
> - nodeId: `node-id` parameter (e.g., `1-2` → `1:2`)

### 3. Extract Screens/Features
Extract the following info from Figma:
- **Page List**: Identify each screen/page
- **Component List**: Buttons, Forms, Modals, etc.
- **Flow**: Navigation relationship between screens
- **State**: State changes of each component (hover, active, disabled, etc.)

### 4. Generate PRD Document
Create `qa-projects/[project-name]/prd.md` file:

```markdown
# [Project Name] PRD

## Overview
- Project Description
- Target Audience
- Core Value

## Page Structure

### 1. [Page Name]
- **Path**: /path
- **Description**: Page description
- **Key Features**:
  - Feature 1
  - Feature 2

### 2. [Page Name]
...

## Core Features

### Feature 1: [Feature Name]
- **Description**: Detailed feature description
- **User Flow**:
  1. Step 1
  2. Step 2
- **Input**: Required inputs
- **Output**: Expected result
- **Exception Handling**: Error cases

## User Roles
- **Admin**: Admin permission description
- **User**: Regular user permission description

## UI Components
- Button List
- Form Field List
- Modal/Popup List

## Non-functional Requirements
- Responsive Breakpoints
- Performance Requirements
- Security Requirements
```

### 5. Verify Generation
Show the generated PRD to the user and request review.

## Completion Message
```
✅ PRD Generation Complete!

📄 File Location: qa-projects/[project-name]/prd.md

Generated Content:
- Pages: N
- Core Features: N
- Components: N

Next Step: /generate-testcases [project-name]
```

## Chain Connection
- **Previous command**: `/init-project`
- **Next command**: `/generate-testcases`

---
description: Initialize New QA Project
---

# /init-project

Creates a new QA project folder and configures initial setting files.

## Usage
```
/init-project [project-name]
```

## Execution Steps

### 1. Collect Project Information
Ask the user for the following information:
- **Project Name**: English, lowercase, use hyphens (e.g., my-web-app)
- **Website URL**: Site address to test
- **Test Environment**: production / staging / development
- **Responsive Support**: Whether mobile testing is required
- **Test Accounts**: Accounts for each role (admin, user, etc.)
- **Notion QA Database URL** (Optional): Notion database URL for creating bug tickets

### 2. Create Folder Structure
```
qa-projects/[project-name]/
├── config.json
├── credentials.json
├── prd.md (empty file)
├── testcases.md (empty file)
├── test-status.json
└── reports/
    └── screenshots/
```

### 3. Create config.json
```json
{
  "projectName": "project-name",
  "baseUrl": "https://example.com",
  "environment": "production",
  "viewports": {
    "desktop": { "width": 1920, "height": 1080 },
    "tablet": { "width": 768, "height": 1024 },
    "mobile": { "width": 375, "height": 812 }
  },
  "testViewports": ["desktop", "mobile"],
  "features": {
    "auth": true,
    "responsive": true,
    "payment": false
  },
  "notionQaPageId": "notion-database-url-or-null",
  "createdAt": "ISO-Date",
  "lastTestedAt": null
}
```

> **Note**: `notionQaPageId` is the Notion database URL.
> Example: `https://www.notion.so/2b73aae9a8948079ade1dc7e4ab8f3fa`
> 
> Required Database Schema: title, Features (multi_select), Description (text)

### 4. Create credentials.json
```json
{
  "accounts": [
    {
      "role": "admin",
      "email": "admin@example.com",
      "password": "********",
      "description": "Administrator account"
    },
    {
      "role": "user",
      "email": "user@example.com",
      "password": "********",
      "description": "Regular user account"
    }
  ]
}
```

### 5. Create test-status.json
```json
{
  "totalCases": 0,
  "completed": 0,
  "passed": 0,
  "failed": 0,
  "skipped": 0,
  "lastRun": null,
  "cases": {}
}
```

## Completion Message
```
✅ Project '[project-name]' created successfully!

Next Steps:
1. If you have a PRD: Run /generate-testcases
2. If you don't have a PRD: Run /generate-prd (Requires Figma file)
```

## Chain Connection
- **Next command**: `/generate-prd` or `/generate-testcases`

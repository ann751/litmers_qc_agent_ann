---
description: Execute Test Cases in Browser
---

# /execute-tests

Executes test cases in a real browser using Browser MCP.

## Usage
```
/execute-tests [project-name]
/execute-tests [project-name] --priority P0
/execute-tests [project-name] --category Authentication
/execute-tests [project-name] --case TC-001
/execute-tests [project-name] --force --case TC-048  # Force re-run completed TC
```

## Options
| Option | Description |
|--------|-------------|
| `--priority` | Execute specific priority only (P0, P1, P2, P3) |
| `--category` | Execute specific category only |
| `--case` | Execute specific test case only |
| `--viewport` | Test specific viewport only (desktop, tablet, mobile) |
| `--force` | Use with `--case`, force re-run completed TC |

---

## Core Rules

### 1. TC Status Determination
| status | Meaning | Handling |
|--------|---------|----------|
| `passed`, `failed`, `skipped` | Completed | Skip |
| `pending` or none | Not executed | Target for execution |
| `running` | Interrupted in previous session | Determine after session recovery |

### 2. Error Handling Principles
| Error Type | Handling | Retry |
|------------|----------|-------|
| Element missing / Click·Input fail / Timeout | Immediately FAILED | ❌ |
| Expected result mismatch / Browser error | Immediately FAILED | ❌ |
| Page load fail | FAILED after 1 retry | ⚠️ 1 time |
| Precondition unmet | Immediately SKIPPED | ❌ |

### 3. Timeout
- **Total TC**: 3 minutes
- **Per Step**: 10 seconds (Page load 30 seconds)
- **Wait Max**: 10 seconds

### 4. Data List Handling
When checking data lists on page:
- **Default**: Check top 10 items only (Performance optimization)
- **When full check needed**: Pagination/Scroll tests, Sort/Filter verification, Total count verification required by TC

```
Example:
✅ "Verify farms are displayed in list" → Check top 10 only
✅ "Verify search results match filter condition" → Check top 10 only
❌ "Verify all 992 farms are loaded" → Full check required
```

---

## Execution Procedures

### Step 1: Load Settings
```
config.json → baseUrl, viewports, notionQaPageId
credentials.json → Test accounts
testcases.md → TC List
test-status.json → Previous execution status
```

### Step 1-1: Check Notion QA Page
```
If notionQaPageId is missing or null:
├─ Request Notion QA Page URL from user
├─ Extract page ID from URL
├─ Save notionQaPageId to config.json
└─ Verify page access with notion-fetch
```

### Step 2: Session Recovery (Handle running status)
```
When 'running' status TC found:
├─ startTime > 5 mins elapsed → Mark failed (error: "Interrupted in previous session")
├─ startTime ≤ 5 mins → Change to pending, retryCount = 1
└─ TC with retryCount ≥ 1 → Immediately mark failed (Prevent infinite loop)
```

### Step 3: Filter Execution Targets
```
Target = TCs with status pending or none
Exclude = passed, failed, skipped, or TCs with retryCount ≥ 1
```

### Step 4: TC Execution Loop
```python
executedInThisSession = []
currentPageUrl = ""  # Track current page URL

for tc in targets:
    # Prevent duplicate execution
    if tc.id in executedInThisSession:
        continue
    
    # Add to execution list
    executedInThisSession.append(tc.id)
    
    # 🔒 Lock status (Mandatory before execution!)
    tc.status = "running"
    tc.startTime = now()
    save(test-status.json)
    
    try:
        # Set preconditions
        setup_preconditions()  # If fails → SKIPPED
        
        # Execute test steps (Update URL on page navigation)
        for step in tc.steps:
            execute_step(step)
            currentPageUrl = get_current_url()  # Update URL after each step
        
        # Verify results
        verify_results()  # If mismatch → FAILED
        
        # Success
        tc.status = "passed"
        
    except error:
        tc.status = "failed"
        tc.error = error.message
        tc.failedAt = currentPageUrl  # 🔴 Record failure location
        tc.failedStep = current_step_number  # Failed step number
        save_screenshot()
    
    # Save results (Mandatory after each TC completion!)
    save(test-status.json)
```

---

## Browser MCP Actions

| Test Action | MCP Function | Timeout |
|-------------|--------------|---------|
| Navigate | `browser_navigate` | 30s |
| Click | `browser_click` | 10s |
| Type Text | `browser_type` | 10s |
| Check Element | `browser_snapshot` | 10s |
| Wait | `browser_wait_for` | Max 10s |
| Screenshot | `browser_take_screenshot` | 5s |
| Select Box | `browser_select_option` | 10s |
| Keyboard | `browser_press_key` | 5s |
| Hover | `browser_hover` | 10s |
| Viewport Change | `browser_resize` | Immediate |

### Current Page URL Tracking
```
Extract current URL from browser_snapshot result
→ Update currentPageUrl after executing each step
→ Save this URL to failedAt/skippedAt upon failure/skip
```

---

## test-status.json Structure

```json
{
  "totalCases": 50,
  "completed": 25,
  "passed": 23,
  "failed": 2,
  "skipped": 1,
  "lastRun": "2024-01-15T10:30:00Z",
  "cases": {
    "TC-001": { 
      "status": "passed", 
      "lastRun": "2024-01-15T10:25:00Z",
      "duration": 3500
    },
    "TC-002": { 
      "status": "failed", 
      "lastRun": "2024-01-15T10:26:00Z",
      "error": "Expected: Redirect to Dashboard, Actual: Stayed on Login Page",
      "failedAt": "https://example.com/login",
      "failedStep": 3,
      "screenshot": "reports/screenshots/TC-002-failed.png",
      "notionTicketId": "abc123-def456"
    },
    "TC-003": {
      "status": "running",
      "startTime": "2024-01-15T10:27:00Z"
    },
    "TC-004": {
      "status": "skipped",
      "lastRun": "2024-01-15T10:28:00Z",
      "skipReason": "Precondition unmet (Email server required)",
      "skippedAt": "https://example.com/settings/email",
      "notionTicketId": "xyz789-abc012"
    }
  }
}
```

### Location Tracking Fields
| Field | Description | Status |
|-------|-------------|--------|
| `failedAt` | Page URL at failure time | failed |
| `failedStep` | Failed test step number | failed |
| `skippedAt` | Page URL at skip time | skipped |

> **Note**: `notionTicketId` is saved when ticket is created, used to prevent duplicate ticket creation.

---

## Progress Display

```
🔄 Testing in progress... [25/50] 50%

✅ TC-001: Login Normal Case - PASSED (3.5s)
❌ TC-002: Login Fail Case - FAILED
   └ Error: Element not found
   └ Location: https://example.com/login (Step 3)
⏭️ TC-003: Password Reset - SKIPPED
   └ Reason: Precondition unmet (Email server required)
   └ Location: https://example.com/settings
```

---

## Notion Ticket Creation

### Trigger Conditions
- After test execution completes
- When there are TCs in `failed` or `skipped` status
- When `notionQaPageId` is configured in config.json

### Notion QA Database (Project-specific setting)
```
Load from notionQaPageId in config.json
→ Check database schema with notion-fetch
→ Extract data_source_id and use for ticket creation
```

### Required Database Schema
| Property | Type | Description | Required |
|----------|------|-------------|----------|
| (title) | title | TC Title | ✅ |
| Features | multi_select | Page Name | ✅ |
| Description | text | TC's note content | ✅ |
| Files & media | file | Screenshot | Optional |

> **Note**: If database doesn't have these Properties, ask user to verify before creating tickets

### Ticket Creation Procedure
```python
# Load Notion settings from config.json
notionDbUrl = config.notionQaPageId

# Check database schema
db_info = notion_fetch(notionDbUrl)
data_source_id = extract_data_source_id(db_info)
title_property = find_title_property(db_info.schema)  # Find title type property name

for tc in cases:
    if tc.status in ["failed", "skipped"]:
        # Check duplicate ticket (Search by same TC-ID)
        existing = notion_search(query=tc.id, data_source_url=f"collection://{data_source_id}")
        
        if not existing:
            # Determine Features value (Extract page name from TC category or failedAt URL)
            feature = determine_feature(tc.category, tc.failedAt)
            # If not in existing options, new one will be created
            
            # Create new ticket
            notion_create_page(
                parent={"data_source_id": data_source_id},
                properties={
                    title_property: f"[{tc.id}] {tc.title}",
                    "Features": feature,  # JSON array
                    "Description": tc.note,  # TC's note content as is
                }
            )
```

### Properties to Set (Minimum)
| Property | Value | Note |
|----------|-------|------|
| Summary | `[TC-XXX] TC Title` | Required (title) |
| Features | Select Page Name | Created if new |
| Description | TC `note` content | Copy as is |

> **Note**: Files & media cannot upload external files directly due to Notion API limitations.
> Include screenshot path in Description or content for reference.

### Notion MCP Tool Usage
| Action | MCP Function |
|--------|--------------|
| Query Database | `notion-fetch` |
| Search Existing Ticket | `notion-search` (use data_source_url) |
| Create Ticket | `notion-create-pages` (use data_source_id) |

---

## Completion Message

```
✅ Test Execution Complete!

📊 Result: 45/50 Passed (90%), 3 Failed, 2 Skipped

❌ Failed: TC-003, TC-015, TC-032
⏭️ Skipped: TC-004, TC-020

📁 Screenshots: qa-projects/[project-name]/reports/screenshots/

🎫 Notion Tickets: 5 created (3 Failed, 2 Skipped)
```

---

## Chain
- **Previous**: `/review-testcases`
- **Next**: `/generate-report`
- **Related**: `/retest-failed` (Rerun failed cases only)

---

## Notion Ticket Example

### Created Ticket (Properties)
```json
{
  "{title_property}": "[TC-003] Verify Region Boundary Filtering",
  "Features": ["Homepage"],
  "Description": "When selecting region filter, only farms in that region should be displayed, but other region farms are also shown."
}
```

### Features Mapping Logic
```python
def determine_feature(category, failedAt_url):
    """
    Determine Features value from TC category or failure URL
    
    1. Analyze failedAt URL path
       - /admin/* → Admin related option
       - / or /home → Homepage
    
    2. Map TC category
       - "Main Page", "Home" → Homepage
       - "Admin" → Admin related
    
    3. If no match → Create new option (use category name)
    """
    # Query existing Features options from database
    existing_options = db_schema.Features.options
    
    # Select most suitable option from URL or category
    # If not found, return new option name (will be auto-created)
```

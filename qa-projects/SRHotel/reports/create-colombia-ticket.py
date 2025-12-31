#!/usr/bin/env python3
"""
Create Notion ticket for Colombia language missing bug
"""
import os
import json
import urllib.request
import urllib.parse
from datetime import datetime

# Load Notion API key from environment
NOTION_API_KEY = os.getenv('NOTION_API_KEY')
if not NOTION_API_KEY:
    print("❌ NOTION_API_KEY not set in environment!")
    print("Please set it with: export NOTION_API_KEY='your_key_here'")
    exit(1)

# Load ticket payload
payload_file = 'notion-ticket-payload-colombia.json'
with open(payload_file, 'r') as f:
    payload = json.load(f)

# Notion API endpoint
NOTION_API_URL = "https://api.notion.com/v1/pages"

# Extract the page data from payload
page_data = payload["pages"][0]
parent = payload["parent"]

# Build the request body
request_body = {
    "parent": parent,
    "properties": page_data["properties"]
}

# Add content if available (as children blocks)
if "content" in page_data:
    content_text = page_data["content"]
    request_body["children"] = [
        {
            "object": "block",
            "type": "paragraph",
            "paragraph": {
                "rich_text": [
                    {
                        "type": "text",
                        "text": {
                            "content": content_text
                        }
                    }
                ]
            }
        }
    ]

# Prepare request
data = json.dumps(request_body).encode('utf-8')
req = urllib.request.Request(
    NOTION_API_URL,
    data=data,
    headers={
        "Authorization": f"Bearer {NOTION_API_KEY}",
        "Content-Type": "application/json",
        "Notion-Version": "2022-06-28"
    }
)

try:
    print("🚀 Creating Notion ticket for Colombia language missing bug...")
    with urllib.request.urlopen(req) as response:
        result = json.loads(response.read().decode('utf-8'))
        page_id = result.get("id", "unknown")
        page_url = result.get("url", "unknown")
        print(f"✅ Ticket created successfully!")
        print(f"   Page ID: {page_id}")
        print(f"   URL: {page_url}")
        
        # Save ticket ID for reference
        print(f"\n📝 Ticket Details:")
        desc = page_data['properties'].get('Description', 'N/A')
        if len(desc) > 50:
            desc = desc[:50] + "..."
        print(f"   Title: {desc}")
        
except urllib.error.HTTPError as e:
    error_body = e.read().decode('utf-8')
    print(f"❌ Failed to create ticket!")
    print(f"   Status Code: {e.code}")
    print(f"   Response: {error_body}")
    exit(1)
except Exception as e:
    print(f"❌ Error creating ticket: {str(e)}")
    exit(1)

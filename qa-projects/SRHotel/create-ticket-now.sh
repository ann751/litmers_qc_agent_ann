#!/bin/bash
# Quick script to create Notion ticket

echo "=========================================="
echo "Notion Ticket Creation Script"
echo "=========================================="
echo ""

# Check if API key is set
if [ -z "$NOTION_API_KEY" ]; then
    echo "❌ NOTION_API_KEY not set!"
    echo ""
    echo "To create the ticket:"
    echo "1. Get API key from: https://www.notion.so/my-integrations"
    echo "2. Run: export NOTION_API_KEY='secret_your_key_here'"
    echo "3. Run this script again: bash create-ticket-now.sh"
    echo ""
    exit 1
fi

# Check if requests is installed
python3 -c "import requests" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "⚠️  Installing requests library..."
    pip install requests
fi

# Run the script
echo "🚀 Creating ticket..."
python3 scripts/create-notion-ticket-direct-api.py

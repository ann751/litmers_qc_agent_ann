#!/usr/bin/env python3
"""
Script to extract Figma design descriptions and format for Google Sheets Template.

Usage:
1. Open Figma design: https://www.figma.com/design/laVunWKbRNSJyGrcFXXc2N/JP-Dali-Client-?node-id=23702-3657
2. Manually extract feature names and descriptions from each module/section
3. Run this script and input the data
4. Copy the output to Google Sheets Template tab
"""

import json
import csv
from datetime import datetime

def collect_figma_data():
    """
    Collect feature and description data from user input.
    Each module should be entered separately.
    """
    print("=" * 70)
    print("Figma Design → Google Sheet Template Converter")
    print("=" * 70)
    print()
    print("Instructions:")
    print("1. Open Figma design in browser")
    print("2. For each module/feature, enter:")
    print("   - Feature name (e.g., '회원 관리', '배너 관리')")
    print("   - Description (copy from Figma)")
    print("3. Type 'done' when finished")
    print()
    
    features = []
    
    while True:
        print("-" * 70)
        feature_name = input("Feature name (or 'done' to finish): ").strip()
        
        if feature_name.lower() == 'done':
            break
        
        if not feature_name:
            print("⚠️  Feature name cannot be empty. Skipping...")
            continue
        
        description = input("Description: ").strip()
        
        if not description:
            print("⚠️  Description cannot be empty. Skipping...")
            continue
        
        features.append({
            'feature': feature_name,
            'description': description
        })
        
        print(f"✅ Added: {feature_name}")
        print()
    
    return features

def format_for_google_sheets(features):
    """
    Format data for Google Sheets CSV format.
    Columns: Features, Descriptions
    """
    print("\n" + "=" * 70)
    print("Formatted Output (CSV format)")
    print("=" * 70)
    print()
    
    # CSV header
    print("Features,Descriptions")
    
    # CSV rows
    for item in features:
        # Escape commas and quotes in CSV
        feature = item['feature'].replace('"', '""')
        description = item['description'].replace('"', '""').replace('\n', ' ')
        print(f'"{feature}","{description}"')
    
    print()
    print("=" * 70)
    print("Copy the above output and paste into Google Sheets Template tab")
    print("=" * 70)

def save_to_json(features, output_file):
    """Save data to JSON file for backup."""
    data = {
        'extracted_at': datetime.utcnow().isoformat() + 'Z',
        'source': 'Figma Design',
        'figma_url': 'https://www.figma.com/design/laVunWKbRNSJyGrcFXXc2N/JP-Dali-Client-?node-id=23702-3657',
        'features': features
    }
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print(f"\n✅ Data saved to: {output_file}")

def main():
    # Collect data from user
    features = collect_figma_data()
    
    if not features:
        print("\n⚠️  No features collected. Exiting.")
        return
    
    print(f"\n✅ Collected {len(features)} features")
    
    # Format for Google Sheets
    format_for_google_sheets(features)
    
    # Save to JSON backup
    output_file = 'qa-projects/jp-dali/figma_extracted_data.json'
    save_to_json(features, output_file)
    
    print("\n📋 Summary:")
    for i, item in enumerate(features, 1):
        print(f"  {i}. {item['feature']}")

if __name__ == "__main__":
    main()


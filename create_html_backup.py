#!/usr/bin/env python3
"""
Create HTML backup from SOLUTION_SUMMARY.md
==========================================

This script creates an HTML version of the solution summary as a backup.
"""

import markdown2
import os
from datetime import datetime

def create_html_from_markdown():
    """Convert SOLUTION_SUMMARY.md to HTML with proper formatting"""
    
    # Read the markdown file
    try:
        with open('SOLUTION_SUMMARY.md', 'r', encoding='utf-8') as f:
            markdown_content = f.read()
    except FileNotFoundError:
        print("❌ SOLUTION_SUMMARY.md not found!")
        return False
    
    # Convert markdown to HTML
    html_content = markdown2.markdown(markdown_content, extras=['tables', 'fenced-code-blocks', 'code-friendly'])
    
    # Add CSS styling for better appearance
    css_styles = """
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            margin: 40px;
            color: #333;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }
        h1 {
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
        }
        h2 {
            color: #34495e;
            border-bottom: 2px solid #ecf0f1;
            padding-bottom: 5px;
            margin-top: 30px;
        }
        h3 {
            color: #7f8c8d;
            margin-top: 25px;
        }
        code {
            background-color: #f8f9fa;
            padding: 2px 4px;
            border-radius: 3px;
            font-family: 'Courier New', monospace;
        }
        pre {
            background-color: #f8f9fa;
            padding: 15px;
            border-radius: 5px;
            border-left: 4px solid #3498db;
            overflow-x: auto;
        }
        table {
            border-collapse: collapse;
            width: 100%;
            margin: 20px 0;
        }
        th, td {
            border: 1px solid #ddd;
            padding: 12px;
            text-align: left;
        }
        th {
            background-color: #3498db;
            color: white;
        }
        tr:nth-child(even) {
            background-color: #f2f2f2;
        }
        .highlight {
            background-color: #fff3cd;
            padding: 10px;
            border-radius: 5px;
            border-left: 4px solid #ffc107;
        }
        .success {
            color: #28a745;
        }
        .warning {
            color: #ffc107;
        }
        .error {
            color: #dc3545;
        }
        .file-structure {
            background-color: #f8f9fa;
            padding: 15px;
            border-radius: 5px;
            font-family: 'Courier New', monospace;
            white-space: pre;
        }
        .footer {
            margin-top: 50px;
            padding-top: 20px;
            border-top: 1px solid #ddd;
            text-align: center;
            color: #666;
        }
    </style>
    """
    
    # Create complete HTML document
    html_document = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>LinkedIn Profile Outreach Automation - Complete Solution</title>
        {css_styles}
    </head>
    <body>
        {html_content}
        <div class="footer">
            <p>Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            <p>LinkedIn Profile Outreach Automation Tool - Complete Solution</p>
            <p>By: PranjayKumar</p>
        </div>
    </body>
    </html>
    """
    
    # Generate filename
    filename = "PranjayKumar_PythonAssignment.html"
    
    try:
        # Save HTML file
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html_document)
        print(f"✅ HTML backup created successfully: {filename}")
        print(f"📄 File size: {os.path.getsize(filename) / 1024:.1f} KB")
        return True
    except Exception as e:
        print(f"❌ Error creating HTML: {e}")
        return False

def main():
    """Main function to create HTML backup"""
    print("Creating HTML backup from SOLUTION_SUMMARY.md")
    print("=" * 45)
    
    if create_html_from_markdown():
        print("🎉 HTML backup created successfully!")
    else:
        print("❌ Failed to create HTML backup.")
    
    print("\n📋 Summary:")
    print("- Filename: PranjayKumar_PythonAssignment.html")
    print("- Content: Complete LinkedIn automation solution")
    print("- Format: Professional HTML with proper styling")

if __name__ == "__main__":
    main() 
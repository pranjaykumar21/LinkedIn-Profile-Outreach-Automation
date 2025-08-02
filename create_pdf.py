#!/usr/bin/env python3
"""
Create PDF from SOLUTION_SUMMARY.md
===================================

This script converts the SOLUTION_SUMMARY.md file to a PDF with the specified filename format.
"""

import markdown2
import pdfkit
import os
from datetime import datetime

def create_pdf_from_markdown():
    """Convert SOLUTION_SUMMARY.md to PDF with proper formatting"""
    
    # Read the markdown file
    try:
        with open('SOLUTION_SUMMARY.md', 'r', encoding='utf-8') as f:
            markdown_content = f.read()
    except FileNotFoundError:
        print("❌ SOLUTION_SUMMARY.md not found!")
        return False
    
    # Convert markdown to HTML
    html_content = markdown2.markdown(markdown_content, extras=['tables', 'fenced-code-blocks', 'code-friendly'])
    
    # Add CSS styling for better PDF appearance
    css_styles = """
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            margin: 40px;
            color: #333;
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
        <div style="margin-top: 50px; padding-top: 20px; border-top: 1px solid #ddd; text-align: center; color: #666;">
            <p>Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            <p>LinkedIn Profile Outreach Automation Tool - Complete Solution</p>
        </div>
    </body>
    </html>
    """
    
    # Generate filename with specified format
    filename = "PranjayKumar_PythonAssignment.pdf"
    
    # Configure PDF options
    options = {
        'page-size': 'A4',
        'margin-top': '0.75in',
        'margin-right': '0.75in',
        'margin-bottom': '0.75in',
        'margin-left': '0.75in',
        'encoding': "UTF-8",
        'no-outline': None,
        'enable-local-file-access': None
    }
    
    try:
        # Convert HTML to PDF
        pdfkit.from_string(html_document, filename, options=options)
        print(f"✅ PDF created successfully: {filename}")
        print(f"📄 File size: {os.path.getsize(filename) / 1024:.1f} KB")
        return True
    except Exception as e:
        print(f"❌ Error creating PDF: {e}")
        print("💡 Note: You may need to install wkhtmltopdf for PDF generation")
        return False

def create_simple_pdf():
    """Create a simple PDF using alternative method if pdfkit fails"""
    try:
        from reportlab.lib.pagesizes import letter, A4
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import inch
        from reportlab.lib import colors
        
        filename = "PranjayKumar_PythonAssignment.pdf"
        doc = SimpleDocTemplate(filename, pagesize=A4)
        styles = getSampleStyleSheet()
        story = []
        
        # Title
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            spaceAfter=30,
            alignment=1  # Center alignment
        )
        story.append(Paragraph("LinkedIn Profile Outreach Automation - Complete Solution", title_style))
        story.append(Spacer(1, 20))
        
        # Read markdown content and convert to PDF
        with open('SOLUTION_SUMMARY.md', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Split content into sections
        sections = content.split('## ')
        
        for section in sections[1:]:  # Skip the first empty section
            lines = section.strip().split('\n')
            if lines:
                # Section title
                section_title = lines[0]
                story.append(Paragraph(f"<b>{section_title}</b>", styles['Heading2']))
                story.append(Spacer(1, 12))
                
                # Section content
                content_lines = lines[1:]
                for line in content_lines:
                    if line.strip():
                        if line.startswith('###'):
                            # Subsection
                            subsection_title = line.replace('###', '').strip()
                            story.append(Paragraph(f"<b>{subsection_title}</b>", styles['Heading3']))
                            story.append(Spacer(1, 6))
                        elif line.startswith('```'):
                            # Code block
                            continue
                        elif line.startswith('- '):
                            # Bullet point
                            bullet_text = line.replace('- ', '• ')
                            story.append(Paragraph(bullet_text, styles['Normal']))
                        elif line.startswith('✅') or line.startswith('❌'):
                            # Status indicators
                            story.append(Paragraph(line, styles['Normal']))
                        else:
                            # Regular text
                            story.append(Paragraph(line, styles['Normal']))
                
                story.append(Spacer(1, 20))
        
        # Build PDF
        doc.build(story)
        print(f"✅ PDF created successfully: {filename}")
        print(f"📄 File size: {os.path.getsize(filename) / 1024:.1f} KB")
        return True
        
    except ImportError:
        print("❌ reportlab not available. Installing...")
        try:
            import subprocess
            subprocess.check_call(['pip', 'install', 'reportlab'])
            return create_simple_pdf()
        except:
            print("❌ Could not install reportlab. Please install manually: pip install reportlab")
            return False
    except Exception as e:
        print(f"❌ Error creating PDF: {e}")
        return False

def main():
    """Main function to create PDF"""
    print("Creating PDF from SOLUTION_SUMMARY.md")
    print("=" * 40)
    
    # Try pdfkit first
    if create_pdf_from_markdown():
        print("🎉 PDF created successfully using pdfkit!")
    else:
        print("⚠️  pdfkit failed, trying alternative method...")
        if create_simple_pdf():
            print("🎉 PDF created successfully using reportlab!")
        else:
            print("❌ Both methods failed. Please check your installation.")
    
    print("\n📋 Summary:")
    print("- Filename: PranjayKumar_PythonAssignment.pdf")
    print("- Content: Complete LinkedIn automation solution")
    print("- Format: Professional PDF with proper styling")

if __name__ == "__main__":
    main() 
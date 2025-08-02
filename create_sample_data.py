#!/usr/bin/env python3
"""
Create Sample Data for LinkedIn Outreach Automation
==================================================

This script creates sample Excel files and data for testing the LinkedIn automation tool.
"""

import pandas as pd
import json

def create_sample_excel_file():
    """Create a sample Excel file with LinkedIn profile data"""
    
    # Sample data
    data = {
        'linkedin_url': [
            'https://www.linkedin.com/in/john-doe-123456/',
            'https://www.linkedin.com/in/jane-smith-789012/',
            'https://www.linkedin.com/in/mike-johnson-345678/',
            'https://www.linkedin.com/in/sarah-wilson-901234/',
            'https://www.linkedin.com/in/david-brown-567890/',
            'https://www.linkedin.com/in/emily-davis-234567/',
            'https://www.linkedin.com/in/robert-miller-890123/',
            'https://www.linkedin.com/in/lisa-anderson-456789/',
            'https://www.linkedin.com/in/thomas-taylor-012345/',
            'https://www.linkedin.com/in/amanda-white-678901/'
        ],
        'name': [
            'John Doe',
            'Jane Smith',
            'Mike Johnson',
            'Sarah Wilson',
            'David Brown',
            'Emily Davis',
            'Robert Miller',
            'Lisa Anderson',
            'Thomas Taylor',
            'Amanda White'
        ],
        'title': [
            'Senior Software Engineer',
            'Marketing Manager',
            'Product Manager',
            'Data Scientist',
            'UX Designer',
            'Business Analyst',
            'Sales Director',
            'HR Specialist',
            'Financial Analyst',
            'Content Strategist'
        ],
        'company': [
            'TechCorp',
            'InnovateInc',
            'StartupXYZ',
            'AnalyticsPro',
            'DesignStudio',
            'ConsultingCo',
            'SalesForce',
            'HR Solutions',
            'FinanceHub',
            'ContentPro'
        ],
        'message_template': [
            'connection_request',
            'community_invite',
            'page_follow',
            'connection_request',
            'community_invite',
            'page_follow',
            'connection_request',
            'community_invite',
            'page_follow',
            'connection_request'
        ]
    }
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    # Save to Excel
    df.to_excel('linkedin_profiles.xlsx', index=False, sheet_name='Profiles')
    
    print("✅ Sample Excel file created: linkedin_profiles.xlsx")
    print(f"   - {len(df)} profiles included")
    print("   - Columns: linkedin_url, name, title, company, message_template")
    
    return df

def create_google_sheets_sample():
    """Create sample data structure for Google Sheets"""
    
    sample_data = [
        {
            'linkedin_url': 'https://www.linkedin.com/in/john-doe-123456/',
            'name': 'John Doe',
            'title': 'Senior Software Engineer',
            'company': 'TechCorp',
            'message_template': 'connection_request'
        },
        {
            'linkedin_url': 'https://www.linkedin.com/in/jane-smith-789012/',
            'name': 'Jane Smith',
            'title': 'Marketing Manager',
            'company': 'InnovateInc',
            'message_template': 'community_invite'
        }
    ]
    
    # Save as JSON for reference
    with open('google_sheets_sample.json', 'w') as f:
        json.dump(sample_data, f, indent=2)
    
    print("✅ Google Sheets sample data created: google_sheets_sample.json")
    print("   Use this structure when setting up your Google Sheet")

def create_custom_config():
    """Create a custom configuration example"""
    
    custom_config = {
        "linkedin_credentials": {
            "email": "your_email@example.com",
            "password": "your_password"
        },
        "message_templates": {
            "connection_request": "Hi {name}, I'm impressed by your work at {company}. Would love to connect!",
            "community_invite": "Hi {name}, we have an amazing community of {company} professionals. Interested in joining?",
            "page_follow": "Hi {name}, our page shares valuable insights for {company} professionals. Check it out!",
            "custom_message": "Hi {name}, I noticed your expertise in {title} at {company}. Would love to connect!"
        },
        "delays": {
            "min_delay": 45,
            "max_delay": 120
        },
        "max_profiles_per_session": 25,
        "additional_settings": {
            "retry_failed": True,
            "max_retries": 3,
            "save_screenshots": False
        }
    }
    
    # Save custom config
    with open('custom_config_example.json', 'w') as f:
        json.dump(custom_config, f, indent=2)
    
    print("✅ Custom configuration example created: custom_config_example.json")
    print("   Use this as a template for your own configuration")

def main():
    """Main function to create all sample data"""
    print("Creating Sample Data for LinkedIn Outreach Automation")
    print("=" * 55)
    
    # Create sample Excel file
    df = create_sample_excel_file()
    
    # Create Google Sheets sample
    create_google_sheets_sample()
    
    # Create custom config example
    create_custom_config()
    
    print("\n" + "=" * 55)
    print("Sample data creation completed!")
    print("\nFiles created:")
    print("- linkedin_profiles.xlsx (Excel file with 10 sample profiles)")
    print("- google_sheets_sample.json (Google Sheets data structure)")
    print("- custom_config_example.json (Custom configuration template)")
    
    print("\nNext steps:")
    print("1. Update config.json with your LinkedIn credentials")
    print("2. Use linkedin_profiles.xlsx or create your own data file")
    print("3. Run: python test_tool.py to verify everything works")
    print("4. Run: python linkedin_outreach_automation.py to start automation")

if __name__ == "__main__":
    main() 
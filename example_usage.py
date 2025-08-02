#!/usr/bin/env python3
"""
Example Usage of LinkedIn Profile Outreach Automation Tool
=========================================================

This script demonstrates how to use the LinkedIn automation tool
with different data sources and configurations.
"""

from linkedin_outreach_automation import LinkedInOutreachAutomation
import json

def example_excel_automation():
    """Example using Excel file as data source"""
    print("=== Excel File Automation Example ===")
    
    # Initialize automation tool
    automation = LinkedInOutreachAutomation("config.json")
    
    # Read profiles from Excel file
    profiles = automation.read_profiles_from_excel("sample_linkedin_profiles.xlsx")
    
    if profiles:
        print(f"Loaded {len(profiles)} profiles from Excel file")
        
        # Run automation (commented out for safety)
        # results = automation.run_automation(profiles, action="connect")
        # automation.save_results(results, "excel_results.json")
        
        # Generate sample report
        sample_results = [
            {
                "profile_url": "https://www.linkedin.com/in/john-doe-123456/",
                "name": "John Doe",
                "action": "connection_request",
                "status": "success",
                "message": "Connection request sent with message: Hi John, I noticed your work at TechCorp and would love to connect!",
                "timestamp": "2024-01-15T14:30:25.123456"
            }
        ]
        
        report = automation.generate_report(sample_results)
        print(report)
    else:
        print("No profiles found in Excel file")

def example_google_sheets_automation():
    """Example using Google Sheets as data source"""
    print("\n=== Google Sheets Automation Example ===")
    
    # Initialize automation tool
    automation = LinkedInOutreachAutomation("config.json")
    
    # Example Google Sheets integration (requires credentials file)
    # sheet_id = "your_google_sheet_id_here"
    # credentials_file = "google_credentials.json"
    # profiles = automation.read_profiles_from_google_sheets(sheet_id, credentials_file)
    
    print("Google Sheets integration requires:")
    print("1. Google Sheets API credentials file")
    print("2. Sheet ID from Google Sheets URL")
    print("3. Proper column structure in the sheet")

def example_custom_configuration():
    """Example with custom configuration"""
    print("\n=== Custom Configuration Example ===")
    
    # Create custom configuration
    custom_config = {
        "linkedin_credentials": {
            "email": "your_email@example.com",
            "password": "your_password"
        },
        "message_templates": {
            "connection_request": "Hi {name}, I'm impressed by your work at {company}. Would love to connect!",
            "community_invite": "Hi {name}, we have an amazing community of {company} professionals. Interested in joining?",
            "page_follow": "Hi {name}, our page shares valuable insights for {company} professionals. Check it out!"
        },
        "delays": {
            "min_delay": 45,
            "max_delay": 120
        },
        "max_profiles_per_session": 25
    }
    
    # Save custom configuration
    with open("custom_config.json", "w") as f:
        json.dump(custom_config, f, indent=2)
    
    print("Custom configuration saved to 'custom_config.json'")
    print("You can use this with: automation = LinkedInOutreachAutomation('custom_config.json')")

def example_batch_processing():
    """Example of processing profiles in batches"""
    print("\n=== Batch Processing Example ===")
    
    automation = LinkedInOutreachAutomation("config.json")
    profiles = automation.read_profiles_from_excel("sample_linkedin_profiles.xlsx")
    
    if profiles:
        # Process profiles in smaller batches
        batch_size = 10
        all_results = []
        
        for i in range(0, len(profiles), batch_size):
            batch = profiles[i:i + batch_size]
            print(f"Processing batch {i//batch_size + 1}: {len(batch)} profiles")
            
            # Run automation for this batch (commented out for safety)
            # batch_results = automation.run_automation(batch, action="connect")
            # all_results.extend(batch_results)
            
            # Simulate delay between batches
            print("Waiting 5 minutes before next batch...")
            # time.sleep(300)  # 5 minutes
        
        # Save all results
        # automation.save_results(all_results, "batch_results.json")
        print("Batch processing completed!")

def main():
    """Main function to run all examples"""
    print("LinkedIn Outreach Automation - Example Usage")
    print("=" * 50)
    
    # Run examples
    example_excel_automation()
    example_google_sheets_automation()
    example_custom_configuration()
    example_batch_processing()
    
    print("\n" + "=" * 50)
    print("Examples completed!")
    print("\nTo run actual automation:")
    print("1. Update config.json with your LinkedIn credentials")
    print("2. Prepare your profile data file")
    print("3. Run: python linkedin_outreach_automation.py")
    print("\n⚠️  Remember to respect LinkedIn's Terms of Service!")

if __name__ == "__main__":
    main() 
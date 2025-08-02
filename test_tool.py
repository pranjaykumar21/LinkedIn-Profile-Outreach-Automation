#!/usr/bin/env python3
"""
Test Script for LinkedIn Profile Outreach Automation Tool
========================================================

This script tests the functionality of the LinkedIn automation tool
without actually performing any automation actions.
"""

import sys
import os
from linkedin_outreach_automation import LinkedInOutreachAutomation, LinkedInProfile
import json

def test_config_loading():
    """Test configuration loading functionality"""
    print("Testing configuration loading...")
    
    try:
        automation = LinkedInOutreachAutomation("config.json")
        print("✅ Configuration loaded successfully")
        print(f"   - Message templates: {len(automation.config['message_templates'])}")
        print(f"   - Delay settings: {automation.config['delays']}")
        return True
    except Exception as e:
        print(f"❌ Configuration loading failed: {e}")
        return False

def test_excel_reading():
    """Test Excel file reading functionality"""
    print("\nTesting Excel file reading...")
    
    try:
        automation = LinkedInOutreachAutomation("config.json")
        profiles = automation.read_profiles_from_excel("sample_linkedin_profiles.xlsx")
        
        if profiles:
            print(f"✅ Excel file read successfully: {len(profiles)} profiles")
            for i, profile in enumerate(profiles[:3]):  # Show first 3 profiles
                print(f"   Profile {i+1}: {profile.name} at {profile.company}")
            return True
        else:
            print("❌ No profiles found in Excel file")
            return False
    except Exception as e:
        print(f"❌ Excel reading failed: {e}")
        return False

def test_profile_creation():
    """Test LinkedInProfile object creation"""
    print("\nTesting profile object creation...")
    
    try:
        profile = LinkedInProfile(
            url="https://www.linkedin.com/in/test-user/",
            name="Test User",
            title="Software Engineer",
            company="Test Company",
            message_template="connection_request"
        )
        
        print("✅ Profile object created successfully")
        print(f"   - URL: {profile.url}")
        print(f"   - Name: {profile.name}")
        print(f"   - Company: {profile.company}")
        return True
    except Exception as e:
        print(f"❌ Profile creation failed: {e}")
        return False

def test_message_templating():
    """Test message template functionality"""
    print("\nTesting message templating...")
    
    try:
        automation = LinkedInOutreachAutomation("config.json")
        
        # Test different message templates
        test_cases = [
            ("connection_request", "John Doe", "TechCorp"),
            ("community_invite", "Jane Smith", "InnovateInc"),
            ("page_follow", "Mike Johnson", "StartupXYZ")
        ]
        
        for template_type, name, company in test_cases:
            template = automation.config["message_templates"][template_type]
            message = template.format(
                name=name.split()[0] if name else "there",
                company=company
            )
            print(f"✅ {template_type}: {message}")
        
        return True
    except Exception as e:
        print(f"❌ Message templating failed: {e}")
        return False

def test_report_generation():
    """Test report generation functionality"""
    print("\nTesting report generation...")
    
    try:
        automation = LinkedInOutreachAutomation("config.json")
        
        # Create sample results
        sample_results = [
            {
                "profile_url": "https://www.linkedin.com/in/john-doe-123456/",
                "name": "John Doe",
                "action": "connection_request",
                "status": "success",
                "message": "Connection request sent successfully",
                "timestamp": "2024-01-15T14:30:25.123456"
            },
            {
                "profile_url": "https://www.linkedin.com/in/jane-smith-789012/",
                "name": "Jane Smith",
                "action": "connection_request",
                "status": "failed",
                "message": "Connect button not found",
                "timestamp": "2024-01-15T14:31:25.123456"
            }
        ]
        
        report = automation.generate_report(sample_results)
        print("✅ Report generated successfully")
        print("Sample report preview:")
        print(report[:500] + "..." if len(report) > 500 else report)
        
        return True
    except Exception as e:
        print(f"❌ Report generation failed: {e}")
        return False

def test_file_operations():
    """Test file saving operations"""
    print("\nTesting file operations...")
    
    try:
        automation = LinkedInOutreachAutomation("config.json")
        
        # Test results saving
        test_results = [
            {
                "profile_url": "https://www.linkedin.com/in/test-user/",
                "name": "Test User",
                "action": "connection_request",
                "status": "success",
                "message": "Test message",
                "timestamp": "2024-01-15T14:30:25.123456"
            }
        ]
        
        automation.save_results(test_results, "test_results.json")
        
        # Verify file was created
        if os.path.exists("test_results.json"):
            print("✅ Results saved successfully")
            
            # Clean up test file
            os.remove("test_results.json")
            print("✅ Test file cleaned up")
            return True
        else:
            print("❌ Results file not created")
            return False
            
    except Exception as e:
        print(f"❌ File operations failed: {e}")
        return False

def run_all_tests():
    """Run all tests and provide summary"""
    print("LinkedIn Outreach Automation Tool - Test Suite")
    print("=" * 50)
    
    tests = [
        ("Configuration Loading", test_config_loading),
        ("Excel File Reading", test_excel_reading),
        ("Profile Object Creation", test_profile_creation),
        ("Message Templating", test_message_templating),
        ("Report Generation", test_report_generation),
        ("File Operations", test_file_operations)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n--- {test_name} ---")
        if test_func():
            passed += 1
    
    print("\n" + "=" * 50)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The tool is ready to use.")
        print("\nNext steps:")
        print("1. Update config.json with your LinkedIn credentials")
        print("2. Prepare your profile data file")
        print("3. Run: python linkedin_outreach_automation.py")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
    
    return passed == total

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1) 
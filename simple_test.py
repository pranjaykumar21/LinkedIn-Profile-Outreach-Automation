#!/usr/bin/env python3
"""
Simple Test Script for LinkedIn Profile Outreach Automation Tool
===============================================================

This script tests the core functionality without requiring all dependencies.
"""

import json
import os
from datetime import datetime

def test_config_loading():
    """Test configuration loading functionality"""
    print("Testing configuration loading...")
    
    try:
        with open("config.json", "r") as f:
            config = json.load(f)
        
        print("✅ Configuration loaded successfully")
        print(f"   - Message templates: {len(config['message_templates'])}")
        print(f"   - Delay settings: {config['delays']}")
        return True
    except Exception as e:
        print(f"❌ Configuration loading failed: {e}")
        return False

def test_excel_file_exists():
    """Test if Excel file exists"""
    print("\nTesting Excel file existence...")
    
    try:
        if os.path.exists("linkedin_profiles.xlsx"):
            print("✅ Excel file exists: linkedin_profiles.xlsx")
            return True
        else:
            print("❌ Excel file not found")
            return False
    except Exception as e:
        print(f"❌ Excel file check failed: {e}")
        return False

def test_sample_data_files():
    """Test if sample data files exist"""
    print("\nTesting sample data files...")
    
    files_to_check = [
        "google_sheets_sample.json",
        "custom_config_example.json"
    ]
    
    all_exist = True
    for file in files_to_check:
        if os.path.exists(file):
            print(f"✅ {file} exists")
        else:
            print(f"❌ {file} not found")
            all_exist = False
    
    return all_exist

def test_message_templating():
    """Test message template functionality"""
    print("\nTesting message templating...")
    
    try:
        with open("config.json", "r") as f:
            config = json.load(f)
        
        # Test different message templates
        test_cases = [
            ("connection_request", "John Doe", "TechCorp"),
            ("community_invite", "Jane Smith", "InnovateInc"),
            ("page_follow", "Mike Johnson", "StartupXYZ")
        ]
        
        for template_type, name, company in test_cases:
            template = config["message_templates"][template_type]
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
        
        # Generate report
        total = len(sample_results)
        successful = len([r for r in sample_results if r["status"] == "success"])
        failed = total - successful
        success_rate = (successful/total*100) if total > 0 else 0
        
        report = f"""
LinkedIn Outreach Automation Report
==================================
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

Summary:
- Total profiles processed: {total}
- Successful actions: {successful}
- Failed actions: {failed}
- Success rate: {success_rate:.1f}%

Detailed Results:
"""
        
        for result in sample_results:
            status_icon = "✅" if result["status"] == "success" else "❌"
            report += f"{status_icon} {result['name']} - {result['action']}: {result['message']}\n"
        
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
        
        with open("test_results.json", "w") as f:
            json.dump(test_results, f, indent=2)
        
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
    print("LinkedIn Outreach Automation Tool - Simple Test Suite")
    print("=" * 55)
    
    tests = [
        ("Configuration Loading", test_config_loading),
        ("Excel File Existence", test_excel_file_exists),
        ("Sample Data Files", test_sample_data_files),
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
    
    print("\n" + "=" * 55)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The tool structure is ready.")
        print("\nNext steps:")
        print("1. Update config.json with your LinkedIn credentials")
        print("2. Install additional dependencies: pip install -r requirements.txt")
        print("3. Run: python linkedin_outreach_automation.py")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
    
    return passed == total

if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1) 
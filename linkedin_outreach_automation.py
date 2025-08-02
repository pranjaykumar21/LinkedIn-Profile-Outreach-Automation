#!/usr/bin/env python3
"""
LinkedIn Profile Outreach Automation Tool
========================================

This tool automates the process of sending connection requests and messages
to LinkedIn profiles from a list stored in Google Sheets or Excel files.
"""

import pandas as pd
import time
import random
import logging
from typing import List, Dict, Optional
from dataclasses import dataclass
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import gspread
from oauth2client.service_account import ServiceAccountCredentials
import openpyxl
import json
import os
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('linkedin_outreach.log'),
        logging.StreamHandler()
    ]
)

@dataclass
class LinkedInProfile:
    """Data class to store LinkedIn profile information"""
    url: str
    name: str = ""
    title: str = ""
    company: str = ""
    message_template: str = ""
    status: str = "pending"

class LinkedInOutreachAutomation:
    """
    Main class for LinkedIn outreach automation
    """
    
    def __init__(self, config_file: str = "config.json"):
        """
        Initialize the automation tool
        
        Args:
            config_file: Path to configuration file
        """
        self.config = self._load_config(config_file)
        self.driver = None
        self.profiles = []
        self.results = []
        
    def _load_config(self, config_file: str) -> Dict:
        """Load configuration from JSON file"""
        try:
            with open(config_file, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            # Default configuration
            return {
                "linkedin_credentials": {
                    "email": "your_email@example.com",
                    "password": "your_password"
                },
                "message_templates": {
                    "connection_request": "Hi {name}, I noticed your work at {company} and would love to connect!",
                    "community_invite": "Hi {name}, I'd love to invite you to join our community of professionals. Would you be interested?",
                    "page_follow": "Hi {name}, I think you'd find value in our page content. Would you like to follow us?"
                },
                "delays": {
                    "min_delay": 30,
                    "max_delay": 90
                },
                "max_profiles_per_session": 50
            }
    
    def read_profiles_from_excel(self, file_path: str, sheet_name: str = "Sheet1") -> List[LinkedInProfile]:
        """
        Read LinkedIn profiles from Excel file
        
        Args:
            file_path: Path to Excel file
            sheet_name: Name of the sheet containing profile data
            
        Returns:
            List of LinkedInProfile objects
        """
        try:
            df = pd.read_excel(file_path, sheet_name=sheet_name)
            profiles = []
            
            for _, row in df.iterrows():
                profile = LinkedInProfile(
                    url=row.get('linkedin_url', ''),
                    name=row.get('name', ''),
                    title=row.get('title', ''),
                    company=row.get('company', ''),
                    message_template=row.get('message_template', 'connection_request')
                )
                profiles.append(profile)
                
            logging.info(f"Successfully loaded {len(profiles)} profiles from Excel file")
            return profiles
            
        except Exception as e:
            logging.error(f"Error reading Excel file: {e}")
            return []
    
    def read_profiles_from_google_sheets(self, sheet_id: str, credentials_file: str) -> List[LinkedInProfile]:
        """
        Read LinkedIn profiles from Google Sheets
        
        Args:
            sheet_id: Google Sheets ID
            credentials_file: Path to Google Sheets API credentials
            
        Returns:
            List of LinkedInProfile objects
        """
        try:
            scope = ['https://spreadsheets.google.com/feeds', 'https://www.googleapis.com/auth/drive']
            credentials = ServiceAccountCredentials.from_json_keyfile_name(credentials_file, scope)
            client = gspread.authorize(credentials)
            
            sheet = client.open_by_key(sheet_id).sheet1
            data = sheet.get_all_records()
            
            profiles = []
            for row in data:
                profile = LinkedInProfile(
                    url=row.get('linkedin_url', ''),
                    name=row.get('name', ''),
                    title=row.get('title', ''),
                    company=row.get('company', ''),
                    message_template=row.get('message_template', 'connection_request')
                )
                profiles.append(profile)
                
            logging.info(f"Successfully loaded {len(profiles)} profiles from Google Sheets")
            return profiles
            
        except Exception as e:
            logging.error(f"Error reading Google Sheets: {e}")
            return []
    
    def setup_driver(self):
        """Initialize Chrome WebDriver with appropriate options"""
        chrome_options = Options()
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
    def login_to_linkedin(self) -> bool:
        """
        Login to LinkedIn using credentials from config
        
        Returns:
            True if login successful, False otherwise
        """
        try:
            self.driver.get("https://www.linkedin.com/login")
            
            # Wait for login form
            email_field = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.ID, "username"))
            )
            password_field = self.driver.find_element(By.ID, "password")
            
            # Enter credentials
            email_field.send_keys(self.config["linkedin_credentials"]["email"])
            password_field.send_keys(self.config["linkedin_credentials"]["password"])
            
            # Click login button
            login_button = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
            login_button.click()
            
            # Wait for successful login
            WebDriverWait(self.driver, 15).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, ".global-nav"))
            )
            
            logging.info("Successfully logged in to LinkedIn")
            return True
            
        except Exception as e:
            logging.error(f"Login failed: {e}")
            return False
    
    def send_connection_request(self, profile: LinkedInProfile) -> Dict:
        """
        Send connection request to a LinkedIn profile
        
        Args:
            profile: LinkedInProfile object
            
        Returns:
            Dictionary with result information
        """
        result = {
            "profile_url": profile.url,
            "name": profile.name,
            "action": "connection_request",
            "status": "failed",
            "message": "",
            "timestamp": datetime.now().isoformat()
        }
        
        try:
            # Navigate to profile
            self.driver.get(profile.url)
            time.sleep(random.uniform(2, 4))
            
            # Look for connect button
            connect_button = None
            try:
                connect_button = WebDriverWait(self.driver, 10).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, "button[aria-label*='Connect']"))
                )
            except TimeoutException:
                # Try alternative selectors
                selectors = [
                    "button[aria-label*='Connect']",
                    "button[aria-label*='connect']",
                    ".artdeco-button--2[aria-label*='Connect']"
                ]
                for selector in selectors:
                    try:
                        connect_button = self.driver.find_element(By.CSS_SELECTOR, selector)
                        break
                    except NoSuchElementException:
                        continue
            
            if not connect_button:
                result["message"] = "Connect button not found"
                return result
            
            # Click connect button
            connect_button.click()
            time.sleep(random.uniform(1, 2))
            
            # Handle note dialog if it appears
            try:
                note_button = WebDriverWait(self.driver, 5).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, "button[aria-label='Add a note']"))
                )
                note_button.click()
                time.sleep(1)
                
                # Add personalized message
                message_template = self.config["message_templates"][profile.message_template]
                personalized_message = message_template.format(
                    name=profile.name.split()[0] if profile.name else "there",
                    company=profile.company
                )
                
                note_field = self.driver.find_element(By.CSS_SELECTOR, "textarea[name='message']")
                note_field.send_keys(personalized_message)
                
                # Send the request
                send_button = self.driver.find_element(By.CSS_SELECTOR, "button[aria-label='Send now']")
                send_button.click()
                
                result["status"] = "success"
                result["message"] = f"Connection request sent with message: {personalized_message}"
                logging.info(f"Connection request sent to {profile.name}")
                
            except TimeoutException:
                # No note dialog, request sent directly
                result["status"] = "success"
                result["message"] = "Connection request sent without note"
                logging.info(f"Connection request sent to {profile.name} (no note)")
            
            # Random delay between requests
            delay = random.uniform(
                self.config["delays"]["min_delay"],
                self.config["delays"]["max_delay"]
            )
            time.sleep(delay)
            
        except Exception as e:
            result["message"] = f"Error: {str(e)}"
            logging.error(f"Error sending connection request to {profile.name}: {e}")
        
        return result
    
    def send_message(self, profile: LinkedInProfile) -> Dict:
        """
        Send a message to a LinkedIn profile (if already connected)
        
        Args:
            profile: LinkedInProfile object
            
        Returns:
            Dictionary with result information
        """
        result = {
            "profile_url": profile.url,
            "name": profile.name,
            "action": "message",
            "status": "failed",
            "message": "",
            "timestamp": datetime.now().isoformat()
        }
        
        try:
            # Navigate to profile
            self.driver.get(profile.url)
            time.sleep(random.uniform(2, 4))
            
            # Look for message button
            message_button = None
            try:
                message_button = WebDriverWait(self.driver, 10).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, "button[aria-label*='Message']"))
                )
            except TimeoutException:
                result["message"] = "Message button not found (may not be connected)"
                return result
            
            # Click message button
            message_button.click()
            time.sleep(random.uniform(2, 3))
            
            # Wait for message dialog
            message_field = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "div[role='textbox']"))
            )
            
            # Prepare message
            message_template = self.config["message_templates"][profile.message_template]
            personalized_message = message_template.format(
                name=profile.name.split()[0] if profile.name else "there",
                company=profile.company
            )
            
            # Send message
            message_field.send_keys(personalized_message)
            time.sleep(1)
            
            send_button = self.driver.find_element(By.CSS_SELECTOR, "button[aria-label='Send message']")
            send_button.click()
            
            result["status"] = "success"
            result["message"] = f"Message sent: {personalized_message}"
            logging.info(f"Message sent to {profile.name}")
            
            # Random delay
            delay = random.uniform(
                self.config["delays"]["min_delay"],
                self.config["delays"]["max_delay"]
            )
            time.sleep(delay)
            
        except Exception as e:
            result["message"] = f"Error: {str(e)}"
            logging.error(f"Error sending message to {profile.name}: {e}")
        
        return result
    
    def run_automation(self, profiles: List[LinkedInProfile], action: str = "connect") -> List[Dict]:
        """
        Run the main automation workflow
        
        Args:
            profiles: List of LinkedInProfile objects
            action: Type of action ('connect' or 'message')
            
        Returns:
            List of result dictionaries
        """
        if not profiles:
            logging.warning("No profiles provided for automation")
            return []
        
        try:
            self.setup_driver()
            
            if not self.login_to_linkedin():
                logging.error("Failed to login to LinkedIn")
                return []
            
            results = []
            max_profiles = min(len(profiles), self.config["max_profiles_per_session"])
            
            for i, profile in enumerate(profiles[:max_profiles]):
                logging.info(f"Processing profile {i+1}/{max_profiles}: {profile.name}")
                
                if action == "connect":
                    result = self.send_connection_request(profile)
                elif action == "message":
                    result = self.send_message(profile)
                else:
                    result = {
                        "profile_url": profile.url,
                        "name": profile.name,
                        "action": action,
                        "status": "failed",
                        "message": f"Unknown action: {action}",
                        "timestamp": datetime.now().isoformat()
                    }
                
                results.append(result)
                
                # Check if we should continue
                if result["status"] == "failed" and "rate limit" in result["message"].lower():
                    logging.warning("Rate limit detected, stopping automation")
                    break
            
            return results
            
        except Exception as e:
            logging.error(f"Automation error: {e}")
            return []
        
        finally:
            if self.driver:
                self.driver.quit()
    
    def save_results(self, results: List[Dict], output_file: str = "outreach_results.json"):
        """Save automation results to JSON file"""
        try:
            with open(output_file, 'w') as f:
                json.dump(results, f, indent=2)
            logging.info(f"Results saved to {output_file}")
        except Exception as e:
            logging.error(f"Error saving results: {e}")
    
    def generate_report(self, results: List[Dict]) -> str:
        """Generate a summary report of the automation results"""
        total = len(results)
        successful = len([r for r in results if r["status"] == "success"])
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
        
        for result in results:
            status_icon = "✅" if result["status"] == "success" else "❌"
            report += f"{status_icon} {result['name']} - {result['action']}: {result['message']}\n"
        
        return report

def main():
    """Main function to run the LinkedIn outreach automation"""
    print("LinkedIn Profile Outreach Automation")
    print("====================================")
    
    # Initialize automation tool
    automation = LinkedInOutreachAutomation()
    
    # Example usage with Excel file
    print("\n1. Reading profiles from Excel file...")
    profiles = automation.read_profiles_from_excel("linkedin_profiles.xlsx")
    
    if not profiles:
        print("No profiles found. Please check your Excel file.")
        return
    
    print(f"Loaded {len(profiles)} profiles")
    
    # Run automation
    print("\n2. Starting automation...")
    results = automation.run_automation(profiles, action="connect")
    
    # Save results
    print("\n3. Saving results...")
    automation.save_results(results)
    
    # Generate and display report
    print("\n4. Generating report...")
    report = automation.generate_report(results)
    print(report)
    
    # Save report to file
    with open("outreach_report.txt", "w") as f:
        f.write(report)
    
    print("\nAutomation completed! Check 'outreach_results.json' and 'outreach_report.txt' for details.")

if __name__ == "__main__":
    main() 
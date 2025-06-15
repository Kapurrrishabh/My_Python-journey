import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime
import pywhatkit
import schedule
import time

# Configuration
USERNAME = "kapurrishab4n70"
STORAGE_FILE = "gfg_progress.json"
PROFILE_URL = f"https://www.geeksforgeeks.org/user/{USERNAME}/"
WHATSAPP_NUMBER = "+919302375354"  # Replace with your WhatsApp number

def get_total_problems_solved():
    """Scrape GFG profile to get current total solved problems"""
    try:
        response = requests.get(PROFILE_URL, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Find the div with text "Problem Solved"
        for div in soup.find_all('div'):
            if div.get_text(strip=True) == "Problem Solved":
                # Get the next sibling with the score class
                score_div = div.find_next_sibling('div', class_='scoreCard_head_left--score__oSi_x')
                if score_div:
                    return int(score_div.text.strip())
        return None
    except Exception as e:
        print(f"Error: {str(e)}")
        return None

def load_previous_data():
    """Load previous total from JSON file"""
    try:
        with open(STORAGE_FILE, 'r') as f:
            data = json.load(f)
            return data.get('total', 0), data.get('date')
    except (FileNotFoundError, json.JSONDecodeError):
        return 0, None

def save_current_data(current_total):
    """Save current total with timestamp"""
    with open(STORAGE_FILE, 'w') as f:
        json.dump({
            'total': current_total,
            'date': datetime.now().isoformat()
        }, f)

def generate_daily_report():
    """Generate progress message with comparison"""
    current_total = get_total_problems_solved()
    if current_total is None:
        return "⚠️ Could not fetch GFG data"
    
    previous_total, last_date = load_previous_data()
    new_problems = current_total - previous_total
    
    save_current_data(current_total)
    
    # Format message
    date_str = datetime.now().strftime("%Y-%m-%d")
    msg = [
        f"📈 GFG Daily Report ({date_str})",
        f"Total Solved: {current_total} problems"
    ]
    
    if last_date:
        formatted_date = last_date[:10]
        msg.append(f"Today's Problems Solved: +{new_problems} problems")
    else:
        msg.append("(First run - no previous data to compare)")
    
    return '\n'.join(msg)

def send_whatsapp_report():
    """Send the daily report via WhatsApp"""
    report = generate_daily_report()
    try:
        # Get current time
        now = datetime.now()
        # Add 2 minutes to current time (pywhatkit needs future time)
        send_time_hour = now.hour
        send_time_minute = now.minute + 2
        
        # Handle minute overflow
        if send_time_minute >= 60:
            send_time_minute %= 60
            send_time_hour += 1
        
        # Handle hour overflow
        if send_time_hour >= 24:
            send_time_hour %= 24
            
        print(f"Sending WhatsApp message at {send_time_hour}:{send_time_minute}")
        pywhatkit.sendwhatmsg(
            WHATSAPP_NUMBER, 
            report, 
            send_time_hour, 
            send_time_minute,
            wait_time=20,
            tab_close=True
        )
        print("WhatsApp message scheduled successfully!")
        return True
    except Exception as e:
        print(f"Error sending WhatsApp message: {str(e)}")
        return False

def scheduled_job():
    """Function to be called by scheduler"""
    print(f"Running scheduled job at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    send_whatsapp_report()

# Schedule the job to run daily at 11:58 PM
schedule.every().day.at("23:55").do(scheduled_job)

# Main execution
if __name__ == "__main__":
    print(f"GFG WhatsApp Reporter started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Current problems solved: {get_total_problems_solved()}")
    print("Waiting for scheduled time (23:58)...")
    
    # Run once for testing (optional)
    send_whatsapp_report()
    
    # Keep the script running
    while True:
        schedule.run_pending()
        time.sleep(60)  # Check every minute

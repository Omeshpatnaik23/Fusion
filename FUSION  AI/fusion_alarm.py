import json
import os
import datetime
import time
import threading
import winsound
from threading import Timer

# Alarm file to store alarms
ALARM_FILE = "fusion_alarms.json"

def load_alarms():
    """Load alarms from file"""
    if os.path.exists(ALARM_FILE):
        try:
            with open(ALARM_FILE, 'r') as f:
                return json.load(f)
        except:
            return []
    return []

def save_alarms(alarms):
    """Save alarms to file"""
    with open(ALARM_FILE, 'w') as f:
        json.dump(alarms, f)

def set_alarm(time_str, label="Alarm"):
    """Set an alarm for a specific time
    
    Args:
        time_str: Time string in format HH:MM or natural language
        label: Optional label for the alarm
    
    Returns:
        Confirmation message
    """
    try:
        # Parse the time string
        alarm_time = parse_time(time_str)
        if not alarm_time:
            return f"Sorry, I couldn't understand the time '{time_str}'. Please use HH:MM format or natural language like '5 minutes' or '2 hours'."
        
        # Format as HH:MM for storage
        time_key = alarm_time.strftime("%H:%M")
        
        # Load existing alarms
        alarms = load_alarms()
        
        # Add new alarm
        alarm = {
            "time": time_key,
            "label": label,
            "created_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "active": True
        }
        alarms.append(alarm)
        
        # Save alarms
        save_alarms(alarms)
        
        # Calculate seconds until alarm
        now = datetime.datetime.now()
        seconds_until_alarm = (alarm_time - now).total_seconds()
        
        if seconds_until_alarm < 0:
            # If time is in the past, assume it's for tomorrow
            seconds_until_alarm += 24 * 60 * 60
        
        # Set up the alarm
        timer = Timer(seconds_until_alarm, lambda: play_alarm(label))
        timer.daemon = True
        timer.start()
        
        # Format for response
        if seconds_until_alarm < 60:
            time_str = f"{int(seconds_until_alarm)} seconds"
        elif seconds_until_alarm < 3600:
            time_str = f"{int(seconds_until_alarm / 60)} minutes"
        else:
            time_str = f"{int(seconds_until_alarm / 3600)} hours and {int((seconds_until_alarm % 3600) / 60)} minutes"
        
        return f"Alarm set for {alarm_time.strftime('%I:%M %p')}. It will ring in {time_str}."
    except Exception as e:
        return f"Failed to set alarm: {str(e)}"

def play_alarm(label):
    """Play alarm sound and display message"""
    # Start alarm in a separate thread so it doesn't block
    alarm_thread = threading.Thread(target=_play_alarm_sound, args=(label,))
    alarm_thread.daemon = True
    alarm_thread.start()
    
    print(f"\n⏰ ALARM: {label} ⏰")
    return f"⏰ ALARM: {label} ⏰"

def _play_alarm_sound(label):
    """Play the alarm sound repeatedly"""
    # Play beep sound 5 times
    for _ in range(5):
        # Frequency in Hz, duration in milliseconds
        winsound.Beep(1000, 500)  # 1000 Hz for 500 milliseconds
        time.sleep(0.5)  # Pause between beeps

def get_alarms():
    """Get all active alarms
    
    Returns:
        String with alarm information
    """
    try:
        # Load alarms
        alarms = load_alarms()
        
        if not alarms:
            return "You don't have any alarms set."
        
        # Filter for active alarms
        active_alarms = [a for a in alarms if a.get("active", True)]
        
        if not active_alarms:
            return "You don't have any active alarms."
        
        result = "Your active alarms:\n"
        for i, alarm in enumerate(active_alarms, 1):
            # Convert 24h to 12h format for display
            time_24h = alarm["time"]
            try:
                time_obj = datetime.datetime.strptime(time_24h, "%H:%M")
                time_12h = time_obj.strftime("%I:%M %p")
            except:
                time_12h = time_24h  # Fallback if parsing fails
                
            result += f"{i}. {time_12h} - {alarm['label']}\n"
        
        return result
    except Exception as e:
        return f"Failed to get alarms: {str(e)}"

def parse_time(time_str):
    """Parse time string to datetime object
    
    Supports:
    - HH:MM (24-hour format)
    - HH:MM AM/PM (12-hour format)
    - Natural language like '5 minutes', '2 hours', etc.
    
    Returns:
        datetime object or None if parsing failed
    """
    try:
        # Try direct parsing (HH:MM)
        if ":" in time_str:
            # Check if it's 12-hour format with AM/PM
            if " am" in time_str.lower() or " pm" in time_str.lower():
                return datetime.datetime.strptime(time_str, "%I:%M %p")
            else:
                # Assume 24-hour format
                time_parts = time_str.split(":")
                hour = int(time_parts[0])
                minute = int(time_parts[1])
                
                now = datetime.datetime.now()
                alarm_time = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
                
                # If the time is in the past, assume it's for tomorrow
                if alarm_time < now:
                    alarm_time += datetime.timedelta(days=1)
                
                return alarm_time
    except:
        pass
    
    # Try natural language parsing
    now = datetime.datetime.now()
    time_lower = time_str.lower()
    
    # Check for "in X minutes/hours" format
    if "minute" in time_lower or "minutes" in time_lower:
        try:
            # Extract the number of minutes
            minutes = int(''.join(filter(str.isdigit, time_lower)))
            return now + datetime.timedelta(minutes=minutes)
        except:
            pass
    
    if "hour" in time_lower or "hours" in time_lower:
        try:
            # Extract the number of hours
            hours = int(''.join(filter(str.isdigit, time_lower)))
            return now + datetime.timedelta(hours=hours)
        except:
            pass
    
    # Failed to parse
    return None
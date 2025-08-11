import json
import os
import datetime
import time
from threading import Timer

# Calendar file to store events
CALENDAR_FILE = "fusion_calendar.json"

def load_calendar():
    """Load calendar events from file"""
    if os.path.exists(CALENDAR_FILE):
        try:
            with open(CALENDAR_FILE, 'r') as f:
                return json.load(f)
        except:
            return []
    return []

def save_calendar(events):
    """Save calendar events to file"""
    with open(CALENDAR_FILE, 'w') as f:
        json.dump(events, f)

def add_calendar_event(date_str, description):
    """Add an event to the calendar
    
    Args:
        date_str: Date string in format YYYY-MM-DD or natural language
        description: Description of the event
    
    Returns:
        Confirmation message
    """
    try:
        # Parse the date string
        parsed_date = parse_date(date_str)
        if not parsed_date:
            return f"Sorry, I couldn't understand the date '{date_str}'. Please use YYYY-MM-DD format or natural language like 'tomorrow' or 'next Monday'."
        
        # Format as YYYY-MM-DD for storage
        date_key = parsed_date.strftime("%Y-%m-%d")
        
        # Load existing events
        events = load_calendar()
        
        # Add new event
        events.append({
            "date": date_key,
            "description": description,
            "created_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        
        # Save events
        save_calendar(events)
        
        # Format date for response
        formatted_date = parsed_date.strftime("%B %d, %Y")
        
        # Set up a reminder if the date is today
        if parsed_date.date() == datetime.datetime.now().date():
            # Remind in 1 minute for testing purposes
            timer = Timer(60, lambda: print(f"REMINDER: {description}"))
            timer.daemon = True
            timer.start()
        
        return f"I've added '{description}' to your calendar for {formatted_date}."
    except Exception as e:
        return f"Failed to add calendar event: {str(e)}"

def get_calendar_events(date_str=None):
    """Get events for a specific date or all upcoming events
    
    Args:
        date_str: Optional date string. If None, returns all upcoming events
    
    Returns:
        String with events information
    """
    try:
        # Load events
        events = load_calendar()
        
        if not events:
            return "You don't have any events in your calendar."
        
        # If date specified, filter for that date
        if date_str:
            parsed_date = parse_date(date_str)
            if not parsed_date:
                return f"Sorry, I couldn't understand the date '{date_str}'."
            
            date_key = parsed_date.strftime("%Y-%m-%d")
            filtered_events = [e for e in events if e["date"] == date_key]
            
            if not filtered_events:
                formatted_date = parsed_date.strftime("%B %d, %Y")
                return f"You don't have any events scheduled for {formatted_date}."
            
            formatted_date = parsed_date.strftime("%B %d, %Y")
            result = f"Events for {formatted_date}:\n"
            for i, event in enumerate(filtered_events, 1):
                result += f"{i}. {event['description']}\n"
            return result
        
        # Otherwise, show all upcoming events
        today = datetime.datetime.now().date()
        upcoming_events = []
        
        for event in events:
            event_date = datetime.datetime.strptime(event["date"], "%Y-%m-%d").date()
            if event_date >= today:
                upcoming_events.append((event_date, event["description"]))
        
        if not upcoming_events:
            return "You don't have any upcoming events in your calendar."
        
        # Sort by date
        upcoming_events.sort()
        
        result = "Your upcoming events:\n"
        current_date = None
        
        for date, description in upcoming_events:
            if date != current_date:
                formatted_date = date.strftime("%B %d, %Y")
                result += f"\n{formatted_date}:\n"
                current_date = date
            
            result += f"- {description}\n"
        
        return result
    except Exception as e:
        return f"Failed to get calendar events: {str(e)}"

def check_today_events():
    """Check for events scheduled for today
    
    Returns:
        String with today's events or None if no events
    """
    try:
        # Load events
        events = load_calendar()
        
        if not events:
            return None
        
        # Get today's date
        today = datetime.datetime.now().strftime("%Y-%m-%d")
        
        # Filter for today's events
        today_events = [e for e in events if e["date"] == today]
        
        if not today_events:
            return None
        
        result = "Here are your events for today:\n"
        for i, event in enumerate(today_events, 1):
            result += f"{i}. {event['description']}\n"
        
        return result
    except:
        return None

def parse_date(date_str):
    """Parse date string to datetime object
    
    Supports:
    - YYYY-MM-DD
    - Natural language like 'tomorrow', 'next Monday', etc.
    
    Returns:
        datetime object or None if parsing failed
    """
    try:
        # Try direct parsing (YYYY-MM-DD)
        return datetime.datetime.strptime(date_str, "%Y-%m-%d")
    except:
        pass
    
    # Try natural language parsing
    today = datetime.datetime.now()
    
    # Convert to lowercase for easier matching
    date_lower = date_str.lower()
    
    if "today" in date_lower:
        return today
    
    if "tomorrow" in date_lower:
        return today + datetime.timedelta(days=1)
    
    if "next week" in date_lower:
        return today + datetime.timedelta(days=7)
    
    # Handle day names
    days = {"monday": 0, "tuesday": 1, "wednesday": 2, "thursday": 3, 
            "friday": 4, "saturday": 5, "sunday": 6}
    
    for day, offset in days.items():
        if day in date_lower:
            # Calculate days until next occurrence of this day
            today_weekday = today.weekday()
            days_ahead = offset - today_weekday
            
            # If the day has already occurred this week, go to next week
            if "next" in date_lower or days_ahead <= 0:
                days_ahead += 7
                
            return today + datetime.timedelta(days=days_ahead)
    
    # Try to parse month and day (e.g., "January 15")
    try:
        # Add current year as default
        with_year = f"{date_str}, {today.year}"
        date = datetime.datetime.strptime(with_year, "%B %d, %Y")
        
        # If the date has already passed this year, assume next year
        if date < today:
            date = date.replace(year=today.year + 1)
            
        return date
    except:
        pass
    
    # Failed to parse
    return None
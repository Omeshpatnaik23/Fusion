import time
import threading
import winsound
from datetime import datetime, timedelta

# Global timer state
active_timer = None

def start_timer(minutes, label="Timer"):
    """Start a countdown timer
    
    Args:
        minutes: Duration in minutes
        label: Timer label
    
    Returns:
        Confirmation message
    """
    global active_timer
    
    try:
        duration = int(minutes)
        if duration <= 0:
            return "Timer duration must be greater than 0 minutes."
        
        if active_timer and active_timer.get("active"):
            return "A timer is already running. Say 'stop timer' to cancel it first."
        
        # Create timer info
        start_time = datetime.now()
        end_time = start_time + timedelta(minutes=duration)
        
        active_timer = {
            "label": label,
            "duration": duration,
            "start_time": start_time,
            "end_time": end_time,
            "active": True
        }
        
        # Start countdown in separate thread
        timer_thread = threading.Thread(target=_run_timer, args=(duration, label))
        timer_thread.daemon = True
        timer_thread.start()
        
        return f"Timer '{label}' started for {duration} minutes. I'll notify you when it's done."
    except ValueError:
        return "Please provide a valid number of minutes."
    except Exception as e:
        return f"Failed to start timer: {str(e)}"

def _run_timer(duration_minutes, label):
    """Run the timer countdown"""
    global active_timer
    
    # Wait for the specified duration
    time.sleep(duration_minutes * 60)
    
    # Check if timer is still active (not cancelled)
    if active_timer and active_timer.get("active"):
        # Play alarm sound
        for _ in range(5):
            winsound.Beep(1000, 500)
            time.sleep(0.3)
        
        # Mark as completed
        active_timer["active"] = False
        print(f"\n⏰ TIMER FINISHED: {label} ⏰")

def stop_timer():
    """Stop the active timer
    
    Returns:
        Confirmation message
    """
    global active_timer
    
    if not active_timer or not active_timer.get("active"):
        return "No active timer to stop."
    
    # Calculate elapsed time
    elapsed = datetime.now() - active_timer["start_time"]
    elapsed_minutes = elapsed.total_seconds() / 60
    
    # Stop the timer
    active_timer["active"] = False
    
    return f"Timer '{active_timer['label']}' stopped after {elapsed_minutes:.1f} minutes."

def get_timer_status():
    """Get current timer status
    
    Returns:
        Timer status message
    """
    global active_timer
    
    if not active_timer or not active_timer.get("active"):
        return "No timer is currently running."
    
    # Calculate remaining time
    now = datetime.now()
    remaining = active_timer["end_time"] - now
    remaining_minutes = remaining.total_seconds() / 60
    
    if remaining_minutes <= 0:
        return f"Timer '{active_timer['label']}' has finished!"
    
    return f"Timer '{active_timer['label']}' has {remaining_minutes:.1f} minutes remaining."
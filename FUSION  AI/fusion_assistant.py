import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os
import time
import wikipedia
import pyjokes
import requests
import random
import json
import subprocess
from threading import Timer
import pyautogui
import pytesseract
from PIL import Image
import cv2
import numpy as np
from deep_translator import GoogleTranslator
from forex_python.converter import CurrencyRates
import socket
import platform
import psutil
import math
import string
from io import BytesIO
import winsound

# Import calendar module
try:
    from fusion_calendar import add_calendar_event, get_calendar_events, check_today_events
except ImportError:
    print("Calendar module not found. Calendar features will be disabled.")
    # Define dummy functions to prevent errors
    def add_calendar_event(date_str, description):
        return "Calendar feature is not available."
    def get_calendar_events(date_str=None):
        return "Calendar feature is not available."
    def check_today_events():
        return None
        
# Import alarm module
try:
    from fusion_alarm import set_alarm, get_alarms, play_alarm
except ImportError:
    print("Alarm module not found. Alarm features will be disabled.")
    # Define dummy functions to prevent errors
    def set_alarm(time_str, label="Alarm"):
        return "Alarm feature is not available."
    def get_alarms():
        return "Alarm feature is not available."
    def play_alarm(label):
        return "Alarm feature is not available."
        
# Import todo list module
try:
    from fusion_todo import add_todo, complete_todo, get_todos
except ImportError:
    print("Todo list module not found. Todo list features will be disabled.")
    # Define dummy functions to prevent errors
    def add_todo(task, priority="medium"):
        return "Todo list feature is not available."
    def complete_todo(task_index):
        return "Todo list feature is not available."
    def get_todos():
        return "Todo list feature is not available."
        
# Import weather module
try:
    from fusion_weather import get_weather, get_forecast, save_api_key
except ImportError:
    print("Weather module not found. Weather features will be disabled.")
    # Define dummy functions to prevent errors
    def get_weather(city="New York"):
        return "Weather feature is not available."
    def get_forecast(city="New York", days=5):
        return "Weather forecast feature is not available."
    def save_api_key(api_key):
        return "Weather API key feature is not available."
        
# Import timer module
try:
    from fusion_timer import start_timer, stop_timer, get_timer_status
except ImportError:
    print("Timer module not found. Timer features will be disabled.")
    def start_timer(minutes, label="Timer"):
        return "Timer feature is not available."
    def stop_timer():
        return "Timer feature is not available."
    def get_timer_status():
        return "Timer feature is not available."
        
# Import contacts module
try:
    from fusion_contacts import add_contact, find_contact, list_contacts, call_contact, email_contact
except ImportError:
    print("Contacts module not found. Contacts features will be disabled.")
    def add_contact(name, phone="", email=""):
        return "Contacts feature is not available."
    def find_contact(name):
        return "Contacts feature is not available."
    def list_contacts():
        return "Contacts feature is not available."
    def call_contact(name):
        return "Contacts feature is not available."
    def email_contact(name):
        return "Contacts feature is not available."
        
# Import file management module
try:
    from fusion_files import create_file, delete_file, list_files, open_file, copy_file, move_file, search_files
except ImportError:
    print("File management module not found. File features will be disabled.")
    def create_file(filename, content=""):
        return "File management feature is not available."
    def delete_file(filename):
        return "File management feature is not available."
    def list_files(directory="."):
        return "File management feature is not available."
    def open_file(filename):
        return "File management feature is not available."
    def copy_file(source, destination):
        return "File management feature is not available."
    def move_file(source, destination):
        return "File management feature is not available."
    def search_files(pattern, directory="."):
        return "File management feature is not available."

# Initialize text-to-speech engine
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # Default voice (male)
engine.setProperty('rate', 180)  # Speed of speech

# Global variables
NOTES_FILE = "fusion_notes.txt"
REMINDERS_FILE = "fusion_reminders.json"
USER_SETTINGS_FILE = "fusion_settings.json"
CONVERSATION_HISTORY_FILE = "fusion_conversation_history.json"
CALENDAR_FILE = "fusion_calendar.json"

# Default settings
user_settings = {
    "voice_index": 0,  # 0 for male, 1 for female (if available)
    "voice_rate": 180,
    "username": "User",
    "active_mode": True,  # Active listening mode
    "privacy_mode": False  # Privacy mode for sensitive information
}

# Conversation history
conversation_history = []

# Load user settings if exists
def load_settings():
    global user_settings
    try:
        if os.path.exists(USER_SETTINGS_FILE):
            with open(USER_SETTINGS_FILE, 'r') as f:
                loaded_settings = json.load(f)
                
                # Update user_settings with loaded values, keeping defaults for missing keys
                for key, value in loaded_settings.items():
                    user_settings[key] = value
                
                # Apply settings
                if len(voices) > user_settings["voice_index"]:
                    engine.setProperty('voice', voices[user_settings["voice_index"]].id)
                engine.setProperty('rate', user_settings["voice_rate"])
    except Exception as e:
        print(f"Error loading settings: {e}")

# Save user settings
def save_settings():
    try:
        with open(USER_SETTINGS_FILE, 'w') as f:
            json.dump(user_settings, f)
    except Exception as e:
        print(f"Error saving settings: {e}")

# Load conversation history
def load_conversation_history():
    global conversation_history
    try:
        if os.path.exists(CONVERSATION_HISTORY_FILE):
            with open(CONVERSATION_HISTORY_FILE, 'r') as f:
                conversation_history = json.load(f)
    except Exception as e:
        print(f"Error loading conversation history: {e}.289*")

# Save conversation history
def save_conversation_history():
    try:
        with open(CONVERSATION_HISTORY_FILE, 'w') as f:
            json.dump(conversation_history[-100:], f)  # Keep only last 100 interactions
    except Exception as e:
        print(f"Error saving conversation history: {e}")

# Load settings at startup
load_settings()
load_conversation_history()

# Initialize speech recognition
recognizer = sr.Recognizer()
microphone = sr.Microphone()

def speak(text):
    """Convert text to speech"""
    engine.say(text)
    engine.runAndWait()

def listen():
    """Listen for user input and return recognized text"""
    with microphone as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)
        
    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio, language='en-US')
        print(f"User said: {query}")
        return query.lower()
    except sr.UnknownValueError:
        print("Sorry, I didn't catch that.")
        return ""
    except sr.RequestError:
        print("Sorry, my speech service is down.")
        return ""

def greet():
    """Greet the user based on time of day and remind of today's events"""
    hour = datetime.datetime.now().hour
    
    if 0 <= hour < 12:
        speak(f"Good morning, {user_settings['username']}!")
    elif 12 <= hour < 18:
        speak(f"Good afternoon, {user_settings['username']}!")
    else:
        speak(f"Good evening, {user_settings['username']}!")
    
    # Check for today's events
    today_events = check_today_events()
    if today_events:
        speak("I am Fusion, your personal assistant. You have events scheduled for today.")
        speak(today_events)
    else:
        speak("I am Fusion, your personal assistant. How can I help you today?")
        
    # Check for active alarms
    try:
        alarms = get_alarms()
        if alarms and "You don't have" not in alarms:
            speak("You have active alarms set.")
            speak(alarms)
    except:
        pass
        
    # Check for high priority todos
    try:
        todos = get_todos()
        if "High Priority" in todos:
            speak("You have high priority tasks on your todo list.")
    except:
        pass

def take_note(text):
    """Save a note to a file"""
    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(NOTES_FILE, "a") as f:
        f.write(f"[{date}] {text}\n")
    return "I've made a note of that."

def read_notes():
    """Read all saved notes"""
    if not os.path.exists(NOTES_FILE):
        return "You don't have any notes yet."
    
    with open(NOTES_FILE, "r") as f:
        notes = f.read()
    
    if notes.strip():
        return "Here are your notes: " + notes
    else:
        return "You don't have any notes yet."

def set_reminder(text, minutes):
    """Set a reminder for the specified number of minutes"""
    reminders = []
    
    # Load existing reminders
    if os.path.exists(REMINDERS_FILE):
        try:
            with open(REMINDERS_FILE, "r") as f:
                reminders = json.load(f)
        except:
            pass
    
    # Add new reminder
    reminder_time = datetime.datetime.now() + datetime.timedelta(minutes=minutes)
    reminder = {
        "text": text,
        "time": reminder_time.strftime("%Y-%m-%d %H:%M:%S")
    }
    reminders.append(reminder)
    
    # Save reminders
    with open(REMINDERS_FILE, "w") as f:
        json.dump(reminders, f)
    
    # Set timer
    timer = Timer(minutes * 60, lambda: speak(f"Reminder: {text}"))
    timer.daemon = True
    timer.start()
    
    return f"I'll remind you about {text} in {minutes} minutes."

def get_news():
    """Get current news headlines from reliable sources"""
    try:
        # Open Google News in the browser
        webbrowser.open("https://news.google.com")
        
        # Get current date for context
        today = datetime.datetime.now().strftime("%B %d, %Y")
        
        # Try to fetch from a reliable news API
        try:
            # Try Reuters RSS feed - very reliable and doesn't require API key
            response = requests.get("https://www.reutersagency.com/feed/", timeout=5)
            
            if response.status_code == 200:
                # Simple extraction of titles from RSS feed
                import re
                titles = re.findall(r'<title>([^<]+)</title>', response.text)
                
                # Remove the first title which is usually the site name
                if titles and len(titles) > 1:
                    titles = titles[1:11]  # Get up to 10 headlines
                    
                    # Format the response
                    response = f"I've opened Google News for you. Here are today's top headlines from Reuters for {today}:\n"
                    for i, headline in enumerate(titles, 1):
                        response += f"{i}. {headline}\n"
                    return response
        except:
            pass
            
        # Fallback to predefined headlines with today's date
        headlines = [
            f"Breaking news and top stories for {today}",
            "Global economic developments and financial market updates",
            "Latest political events and government policy changes",
            "Recent technology innovations and digital transformation news",
            "Health and science breakthroughs and research findings",
            "Climate change initiatives and environmental updates",
            "Sports highlights and major competition results",
            "Entertainment industry news and celebrity updates",
            "Business mergers, acquisitions, and corporate announcements",
            "Education sector developments and academic research highlights"
        ]
        
        # Format the response
        response = f"I've opened Google News for you. Here are the top news categories for {today}:\n"
        for i, headline in enumerate(headlines, 1):
            response += f"{i}. {headline}\n"
            
        return response
    except Exception as e:
        # Open Google News in the browser anyway
        webbrowser.open("https://news.google.com")
        return f"I've opened Google News for you. You can browse the latest headlines there."

def get_random_fact():
    """Return a random interesting fact"""
    facts = [
        "The shortest war in history was between Britain and Zanzibar in 1896. It lasted only 38 minutes.",
        "A day on Venus is longer than a year on Venus.",
        "The world's oldest known living tree is over 5,000 years old.",
        "Honey never spoils. Archaeologists have found pots of honey in ancient Egyptian tombs that are over 3,000 years old and still perfectly good to eat.",
        "Octopuses have three hearts.",
        "The Great Wall of China is not visible from space with the naked eye.",
        "20% of Earth's oxygen is produced by the Amazon rainforest.",
        "A bolt of lightning is five times hotter than the surface of the sun.",
        "Bananas are berries, but strawberries aren't.",
        "The Eiffel Tower can be 15 cm taller during the summer due to thermal expansion."
    ]
    return random.choice(facts)

def open_application(app_name):
    """Open a specified application"""
    try:
        if "notepad" in app_name:
            subprocess.Popen(["notepad.exe"])
            return f"Opening Notepad"
        elif "calculator" in app_name:
            subprocess.Popen(["calc.exe"])
            return f"Opening Calculator"
        elif "paint" in app_name:
            subprocess.Popen(["mspaint.exe"])
            return f"Opening Paint"
        elif "word" in app_name:
            subprocess.Popen(["winword.exe"])
            return f"Opening Microsoft Word"
        elif "excel" in app_name:
            subprocess.Popen(["excel.exe"])
            return f"Opening Microsoft Excel"
        else:
            return f"I don't know how to open {app_name}. I can open notepad, calculator, paint, word, or excel."
    except Exception as e:
        return f"I couldn't open {app_name}: {str(e)}"

def change_voice():
    """Toggle between available voices"""
    global user_settings
    
    # Toggle between available voices
    current_index = user_settings["voice_index"]
    new_index = (current_index + 1) % len(voices) if len(voices) > 1 else 0
    
    user_settings["voice_index"] = new_index
    engine.setProperty('voice', voices[new_index].id)
    save_settings()
    
    voice_name = "male" if new_index == 0 else "female"
    return f"I've changed my voice to {voice_name}."

def take_screenshot():
    """Take a screenshot and save it"""
    try:
        # Create screenshots directory if it doesn't exist
        if not os.path.exists("screenshots"):
            os.makedirs("screenshots")
            
        # Take screenshot and save with timestamp
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"screenshots/screenshot_{timestamp}.png"
        screenshot = pyautogui.screenshot()
        screenshot.save(filename)
        return f"Screenshot saved as {filename}"
    except Exception as e:
        return f"Failed to take screenshot: {str(e)}"

def read_screen_text():
    """Capture screen and extract text using OCR"""
    try:
        # Take screenshot
        screenshot = pyautogui.screenshot()
        screenshot_np = np.array(screenshot)
        
        # Convert to grayscale for better OCR
        gray = cv2.cvtColor(screenshot_np, cv2.COLOR_BGR2GRAY)
        
        # Extract text using pytesseract
        text = pytesseract.image_to_string(gray)
        
        if text.strip():
            # Save the text to a file
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"screen_text_{timestamp}.txt"
            with open(filename, "w") as f:
                f.write(text)
            return f"I found the following text on your screen: {text[:100]}... (Full text saved to {filename})"
        else:
            return "I couldn't find any text on your screen."
    except Exception as e:
        return f"Failed to read screen text: {str(e)}"

def translate_text(text, target_language="es"):
    """Translate text to the specified language"""
    try:
        translator = GoogleTranslator(source='auto', target=target_language)
        translation = translator.translate(text)
        return f"Translation: {translation}"
    except Exception as e:
        return f"Translation failed: {str(e)}"

def convert_currency(amount, from_currency, to_currency):
    """Convert currency from one type to another"""
    try:
        c = CurrencyRates()
        result = c.convert(from_currency.upper(), to_currency.upper(), float(amount))
        return f"{amount} {from_currency.upper()} is equal to {result:.2f} {to_currency.upper()}"
    except Exception as e:
        return f"Currency conversion failed: {str(e)}"

def control_smart_home(device, action):
    """Simulate controlling smart home devices"""
    devices = ["lights", "thermostat", "tv", "fan", "door", "blinds"]
    actions = {
        "lights": ["on", "off", "dim", "brighten"],
        "thermostat": ["increase", "decrease", "set"],
        "tv": ["on", "off", "channel", "volume"],
        "fan": ["on", "off", "speed"],
        "door": ["lock", "unlock"],
        "blinds": ["open", "close"]
    }
    
    if device in devices:
        if action in actions.get(device, []):
            return f"OK, {action} the {device}. (This is a simulation)"
        else:
            return f"I don't know how to {action} the {device}."
    else:
        return f"I don't know how to control the {device}."

def get_health_tip():
    """Return a random health tip"""
    tips = [
        "Drink at least 8 glasses of water daily to stay hydrated.",
        "Try to get 7-8 hours of sleep each night for optimal health.",
        "Take short breaks every hour when working at a computer to reduce eye strain.",
        "Regular physical activity can help reduce stress and improve mood.",
        "Eating a variety of colorful fruits and vegetables provides essential nutrients.",
        "Practice mindful eating by savoring each bite and eating slowly.",
        "Regular stretching can improve flexibility and reduce muscle tension.",
        "Deep breathing exercises can help reduce stress and anxiety.",
        "Limit screen time before bed to improve sleep quality.",
        "Regular handwashing is one of the best ways to prevent illness."
    ]
    return "Here's a health tip for you: " + random.choice(tips)

def recommend_music(mood):
    """Recommend music based on mood"""
    music_recommendations = {
        "happy": ["'Happy' by Pharrell Williams", "'Good Vibrations' by The Beach Boys", "'Walking on Sunshine' by Katrina and The Waves"],
        "sad": ["'Someone Like You' by Adele", "'Fix You' by Coldplay", "'Hurt' by Johnny Cash"],
        "relaxed": ["'Weightless' by Marconi Union", "'Claire de Lune' by Debussy", "'Watermark' by Enya"],
        "energetic": ["'Eye of the Tiger' by Survivor", "'Can't Stop the Feeling' by Justin Timberlake", "'Uptown Funk' by Mark Ronson ft. Bruno Mars"],
        "focused": ["'Experience' by Ludovico Einaudi", "'Time' by Hans Zimmer", "'Divenire' by Ludovico Einaudi"]
    }
    
    if mood.lower() in music_recommendations:
        songs = music_recommendations[mood.lower()]
        return f"For a {mood} mood, I recommend: {', '.join(songs)}"
    else:
        return f"I don't have recommendations for {mood} mood yet. Try happy, sad, relaxed, energetic, or focused."

def get_motivation_quote():
    """Return a random motivational quote"""
    quotes = [
        "The only way to do great work is to love what you do. - Steve Jobs",
        "It does not matter how slowly you go as long as you do not stop. - Confucius",
        "Success is not final, failure is not fatal: It is the courage to continue that counts. - Winston Churchill",
        "Believe you can and you're halfway there. - Theodore Roosevelt",
        "The future belongs to those who believe in the beauty of their dreams. - Eleanor Roosevelt",
        "Don't watch the clock; do what it does. Keep going. - Sam Levenson",
        "The secret of getting ahead is getting started. - Mark Twain",
        "I have not failed. I've just found 10,000 ways that won't work. - Thomas Edison",
        "The only limit to our realization of tomorrow is our doubts of today. - Franklin D. Roosevelt",
        "It always seems impossible until it's done. - Nelson Mandela"
    ]
    return random.choice(quotes)

def play_youtube_music(song_name):
    """Play a song on YouTube"""
    try:
        # Check if the request is for a song from a movie
        if "from" in song_name:
            parts = song_name.split("from")
            song = parts[0].strip()
            movie = parts[1].strip()
            # Format the search query for YouTube with song and movie
            query = f"{song} {movie} official video"
        else:
            # Format the search query for YouTube
            query = f"{song_name} official video"
        
        # Format query for URL
        formatted_query = query.replace(' ', '+')
        
        # Use standard YouTube search URL
        url = f"https://www.youtube.com/results?search_query={formatted_query}"
        
        # Open YouTube search results
        webbrowser.open(url)
        
        # Use subprocess to simulate clicking on the first video
        # This will work on Windows
        time.sleep(2)  # Wait for the page to load
        pyautogui.click(x=640, y=360)  # Click near the center of the screen where the first video usually is
        
        return f"Playing {song_name} on YouTube"
    except Exception as e:
        return f"Failed to play music: {str(e)}"

def show_location(location):
    """Show a location on Google Maps"""
    try:
        # Format the location for URL
        formatted_location = location.replace(' ', '+')
        
        # Create Google Maps URL
        url = f"https://www.google.com/maps/search/?api=1&query={formatted_location}"
        
        # Open Google Maps in browser
        webbrowser.open(url)
        
        return f"Showing {location} on Google Maps"
    except Exception as e:
        return f"Failed to show location: {str(e)}"

# NEW FEATURES

def get_system_info():
    """Get system information"""
    try:
        info = []
        info.append(f"System: {platform.system()} {platform.version()}")
        info.append(f"Processor: {platform.processor()}")
        info.append(f"Architecture: {platform.architecture()[0]}")
        info.append(f"Hostname: {socket.gethostname()}")
        info.append(f"IP Address: {socket.gethostbyname(socket.gethostname())}")
        info.append(f"RAM: {round(psutil.virtual_memory().total / (1024.0 **3))} GB")
        info.append(f"CPU Usage: {psutil.cpu_percent()}%")
        info.append(f"Memory Usage: {psutil.virtual_memory().percent}%")
        
        return "Here's your system information:\n" + "\n".join(info)
    except Exception as e:
        return f"Failed to get system information: {str(e)}"

def generate_password(length=12):
    """Generate a secure random password"""
    try:
        if length < 8:
            length = 8  # Minimum secure length
            
        # Define character sets
        lowercase = string.ascii_lowercase
        uppercase = string.ascii_uppercase
        digits = string.digits
        special = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        
        # Ensure at least one character from each set
        password = [
            random.choice(lowercase),
            random.choice(uppercase),
            random.choice(digits),
            random.choice(special)
        ]
        
        # Fill the rest with random characters from all sets
        all_chars = lowercase + uppercase + digits + special
        password.extend(random.choice(all_chars) for _ in range(length - 4))
        
        # Shuffle the password characters
        random.shuffle(password)
        
        return "Here's your secure password: " + "".join(password)
    except Exception as e:
        return f"Failed to generate password: {str(e)}"

def solve_math(expression):
    """Solve a mathematical expression"""
    try:
        # Remove common speech recognition artifacts
        expression = expression.replace('x', '*')
        expression = expression.replace('times', '*')
        expression = expression.replace('divided by', '/')
        expression = expression.replace('plus', '+')
        expression = expression.replace('minus', '-')
        expression = expression.replace('to the power of', '**')
        expression = expression.replace('squared', '**2')
        expression = expression.replace('cubed', '**3')
        
        # Evaluate the expression
        result = eval(expression)
        
        return f"The result of {expression} is {result}"
    except Exception as e:
        return f"I couldn't solve that math problem: {str(e)}"

def toggle_privacy_mode():
    """Toggle privacy mode for sensitive information"""
    global user_settings
    
    # Ensure privacy_mode exists in user_settings
    if "privacy_mode" not in user_settings:
        user_settings["privacy_mode"] = False
    
    # Toggle the mode
    user_settings["privacy_mode"] = not user_settings.get("privacy_mode", False)
    save_settings()
    
    if user_settings["privacy_mode"]:
        return "Privacy mode is now ON. I'll be more careful with sensitive information."
    else:
        return "Privacy mode is now OFF."

def remember_conversation(user_query, assistant_response):
    """Remember conversation for context awareness"""
    global conversation_history, user_settings
    
    # Ensure privacy_mode exists in user_settings
    if "privacy_mode" not in user_settings:
        user_settings["privacy_mode"] = False
        save_settings()
    
    # Don't store conversations in privacy mode
    if user_settings.get("privacy_mode", False):
        return
        
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    conversation_history.append({
        "timestamp": timestamp,
        "user": user_query,
        "assistant": assistant_response
    })
    
    # Save periodically (every 10 interactions)
    if len(conversation_history) % 10 == 0:
        save_conversation_history()

def get_conversation_history():
    """Get recent conversation history"""
    if not conversation_history:
        return "We haven't had any conversations yet."
    
    # Get last 5 interactions
    recent = conversation_history[-5:]
    result = "Here are our recent conversations:\n"
    
    for item in recent:
        result += f"[{item['timestamp']}]\n"
        result += f"You: {item['user']}\n"
        result += f"Me: {item['assistant']}\n\n"
    
    return result

def get_response(query):
    """Generate response based on user query"""
    response = ""
    
    # Timer functionality
    if any(phrase in query for phrase in ["start timer", "set timer", "timer for"]):
        # Extract duration and label
        duration = None
        label = "Timer"
        
        # Look for numbers (duration)
        words = query.split()
        for i, word in enumerate(words):
            if word.isdigit():
                duration = word
                # Look for label after duration
                if i < len(words) - 1:
                    remaining_words = words[i+1:]
                    if remaining_words and remaining_words[0] not in ["minutes", "minute", "min"]:
                        label = " ".join(remaining_words).replace("minutes", "").replace("minute", "").strip()
                break
        
        if not duration:
            speak("How many minutes should I set the timer for?")
            duration_response = listen()
            if duration_response and duration_response.isdigit():
                duration = duration_response
            else:
                return "Timer creation cancelled."
        
        return start_timer(duration, label)
    
    elif "stop timer" in query or "cancel timer" in query:
        return stop_timer()
    
    elif "timer status" in query or "check timer" in query:
        return get_timer_status()
    
    # Contacts functionality
    elif any(phrase in query for phrase in ["add contact", "save contact", "new contact"]):
        # Extract name, phone, email
        contact_info = query.replace("add contact", "").replace("save contact", "").replace("new contact", "").strip()
        
        if not contact_info:
            speak("What's the contact's name?")
            name = listen()
            if not name:
                return "Contact creation cancelled."
            
            speak("What's their phone number? Say 'skip' if you don't want to add one.")
            phone = listen()
            if phone and "skip" in phone.lower():
                phone = ""
            
            speak("What's their email address? Say 'skip' if you don't want to add one.")
            email = listen()
            if email and "skip" in email.lower():
                email = ""
            
            return add_contact(name, phone, email)
        else:
            # Try to parse name from the query
            return add_contact(contact_info)
    
    elif any(phrase in query for phrase in ["find contact", "search contact", "look up"]):
        name = query.replace("find contact", "").replace("search contact", "").replace("look up", "").strip()
        
        if not name:
            speak("Who are you looking for?")
            name = listen()
            if not name:
                return "Contact search cancelled."
        
        return find_contact(name)
    
    elif "list contacts" in query or "show contacts" in query or "my contacts" in query:
        return list_contacts()
    
    elif "call" in query:
        name = query.replace("call", "").strip()
        if name:
            return call_contact(name)
        else:
            speak("Who would you like to call?")
            name = listen()
            if name:
                return call_contact(name)
            return "Call cancelled."
    
    elif "email" in query and any(word in query for word in ["send", "write", "compose"]):
        name = query.replace("email", "").replace("send", "").replace("write", "").replace("compose", "").strip()
        if name:
            return email_contact(name)
        else:
            speak("Who would you like to email?")
            name = listen()
            if name:
                return email_contact(name)
            return "Email cancelled."
    
    # File management functionality
    elif "create file" in query or "make file" in query:
        filename = query.replace("create file", "").replace("make file", "").strip()
        
        if not filename:
            speak("What should I name the file?")
            filename = listen()
            if not filename:
                return "File creation cancelled."
        
        return create_file(filename)
    
    elif "delete file" in query or "remove file" in query:
        filename = query.replace("delete file", "").replace("remove file", "").strip()
        
        if not filename:
            speak("Which file should I delete?")
            filename = listen()
            if not filename:
                return "File deletion cancelled."
        
        return delete_file(filename)
    
    elif "list files" in query or "show files" in query:
        return list_files()
    
    elif "open file" in query:
        filename = query.replace("open file", "").strip()
        
        if not filename:
            speak("Which file should I open?")
            filename = listen()
            if not filename:
                return "File opening cancelled."
        
        return open_file(filename)
    
    elif "search files" in query or "find files" in query:
        pattern = query.replace("search files", "").replace("find files", "").strip()
        
        if not pattern:
            speak("What should I search for?")
            pattern = listen()
            if not pattern:
                return "File search cancelled."
        
        return search_files(pattern)
    
    # Todo list functionality
    elif any(phrase in query for phrase in ["add todo", "add task", "add to my list", "add to todo"]):
        # Extract task and priority
        task = None
        priority = "medium"
        
        # Remove command words
        task_text = query.replace("add todo", "").replace("add task", "").replace("add to my list", "").replace("add to todo", "").strip()
        
        # Check for priority indicators
        if "high priority" in task_text:
            priority = "high"
            task = task_text.replace("high priority", "").strip()
        elif "low priority" in task_text:
            priority = "low"
            task = task_text.replace("low priority", "").strip()
        else:
            task = task_text
        
        # If we couldn't parse automatically, ask for details
        if not task:
            speak("What task would you like to add to your todo list?")
            task = listen()
            if not task:
                return "Todo creation cancelled."
            
            speak("What priority is this task? High, medium, or low?")
            priority_response = listen()
            if priority_response:
                if "high" in priority_response.lower():
                    priority = "high"
                elif "low" in priority_response.lower():
                    priority = "low"
                else:
                    priority = "medium"
        
        # Add the task
        return add_todo(task, priority)
    
    elif any(phrase in query for phrase in ["complete todo", "mark task", "mark as done", "complete task"]):
        # Try to extract task number
        task_num = None
        
        # Look for numbers in the query
        words = query.split()
        for word in words:
            if word.isdigit():
                task_num = word
                break
        
        # If we couldn't parse automatically, ask for details
        if not task_num:
            speak("Which task number would you like to mark as completed?")
            task_num = listen()
            if not task_num or not task_num.isdigit():
                return "Todo completion cancelled."
        
        # Complete the task
        return complete_todo(task_num)
    
    elif any(phrase in query for phrase in ["show todos", "list todos", "show tasks", "my todo list", "show my tasks"]):
        return get_todos()
    
    # Weather functionality
    elif "weather" in query and "api key" in query:
        # Extract API key
        api_key = query.split("key")[-1].strip()
        
        if not api_key:
            speak("What is your OpenWeatherMap API key?")
            api_key = listen()
            if not api_key:
                return "Weather API key setup cancelled."
        
        # Save the API key
        return save_api_key(api_key)
    
    elif "weather" in query and "forecast" in query:
        # Try to extract city name
        city = "New York"  # Default
        
        # Look for city indicators
        city_indicators = ["in", "for"]
        for indicator in city_indicators:
            if indicator in query:
                parts = query.split(indicator, 1)
                if len(parts) == 2:
                    possible_city = parts[1].strip()
                    if possible_city:
                        city = possible_city
                        break
        
        # Get the forecast
        return get_forecast(city)
    
    elif "weather" in query:
        # Try to extract city name
        city = "New York"  # Default
        
        # Look for city indicators
        city_indicators = ["in", "for"]
        for indicator in city_indicators:
            if indicator in query:
                parts = query.split(indicator, 1)
                if len(parts) == 2:
                    possible_city = parts[1].strip()
                    if possible_city:
                        city = possible_city
                        break
        
        # Get the weather
        return get_weather(city)
    
    # Alarm functionality
    elif any(word in query for word in ["set alarm", "wake me", "set an alarm", "create alarm"]):
        # Extract time and label
        time_str = None
        label = "Alarm"
        
        # Look for time patterns
        time_indicators = ["for", "at", "in"]
        for indicator in time_indicators:
            if indicator in query:
                parts = query.split(indicator, 1)
                if len(parts) == 2:
                    # The part after the indicator might contain the time
                    time_str = parts[1].strip()
                    # Extract label from the first part if it exists
                    possible_label = parts[0].replace("set alarm", "").replace("wake me", "").replace("set an alarm", "").replace("create alarm", "").strip()
                    if possible_label:
                        label = possible_label
                    break
        
        # If we couldn't parse automatically, ask for details
        if not time_str:
            speak("For what time would you like to set the alarm? You can say a time like '7:30 AM' or '5 minutes'.")
            time_str = listen()
            if not time_str:
                return "Alarm creation cancelled."
            
            speak("What would you like to call this alarm?")
            label_response = listen()
            if label_response:
                label = label_response
        
        # Set the alarm
        return set_alarm(time_str, label)
    
    elif any(phrase in query for phrase in ["show alarms", "check alarms", "list alarms", "my alarms", "view alarms"]):
        return get_alarms()
    
    # Calendar events - check for viewing calendar first
    elif "calendar" in query and any(word in query for word in ["show", "check", "view", "what", "display", "see", "list", "get"]):
        # Check if a specific date is mentioned
        date_str = None
        date_indicators = ["for", "on", "at"]
        
        for indicator in date_indicators:
            if indicator in query:
                parts = query.split(indicator, 1)
                if len(parts) == 2:
                    date_str = parts[1].strip()
                    break
        
        # Get events
        print(f"Getting calendar events for date: {date_str}")
        response = get_calendar_events(date_str)
        print(f"Calendar response: {response}")
        return response
    
    # Calendar events - adding events
    elif "calendar" in query or any(phrase in query for phrase in ["add event", "add to calendar", "schedule", "add reminder for", "show events", "my events", "what's on my schedule"]):
        # Extract date and description
        date_str = None
        description = None
        
        # Look for date patterns
        date_indicators = ["on", "for", "at"]
        for indicator in date_indicators:
            if indicator in query:
                parts = query.split(indicator, 1)
                if len(parts) == 2:
                    # The part after the indicator might contain the date
                    possible_date = parts[1].strip()
                    # Extract description from the first part
                    possible_desc = parts[0].replace("add event", "").replace("add to calendar", "").replace("schedule", "").replace("add reminder for", "").strip()
                    
                    # If we found something that looks like a date and description
                    if possible_date and possible_desc:
                        date_str = possible_date
                        description = possible_desc
                        break
        
        # If we couldn't parse automatically, ask for details
        if not date_str or not description:
            speak("What event would you like to add to your calendar?")
            description = listen()
            if description:
                speak("For what date? You can say a date like 'January 15' or 'next Monday'.")
                date_str = listen()
                if not date_str:
                    return "Calendar event creation cancelled."
            else:
                return "Calendar event creation cancelled."
        
        # Add the event
        response = add_calendar_event(date_str, description)
    
    # Calendar events are now handled at the beginning of the function
    
    # Time and date
    elif "time" in query:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        response = f"The current time is {current_time}"
    
    elif "date" in query:
        current_date = datetime.datetime.now().strftime("%B %d, %Y")
        response = f"Today's date is {current_date}"
    
    # System information
    elif "system info" in query or "computer info" in query or "device info" in query:
        response = get_system_info()
    
    # Password generation
    elif "generate password" in query or "create password" in query:
        length = 12  # Default length
        
        # Try to extract length
        if "character" in query or "characters" in query:
            words = query.split()
            for i, word in enumerate(words):
                if word.isdigit() and i < len(words) - 1:
                    if words[i+1].startswith("character"):
                        length = int(word)
                        break
        
        response = generate_password(length)
    
    # Math calculations
    elif any(word in query for word in ["calculate", "compute", "solve", "what is"]):
        # Extract the math expression
        expression = ""
        if "calculate" in query:
            expression = query.replace("calculate", "").strip()
        elif "compute" in query:
            expression = query.replace("compute", "").strip()
        elif "solve" in query:
            expression = query.replace("solve", "").strip()
        elif "what is" in query:
            expression = query.replace("what is", "").strip()
        
        if expression:
            response = solve_math(expression)
    
    # Privacy mode
    elif "privacy mode" in query or "private mode" in query:
        response = toggle_privacy_mode()
    
    # Conversation history
    elif "conversation history" in query or "what did we talk about" in query:
        response = get_conversation_history()
    
    # Information queries
    elif "wikipedia" in query:
        speak("Searching Wikipedia...")
        query = query.replace("wikipedia", "")
        try:
            results = wikipedia.summary(query, sentences=2)
            response = f"According to Wikipedia, {results}"
        except:
            response = "Sorry, I couldn't find that on Wikipedia."
    
    elif "search" in query:
        search_term = query.replace("search", "").strip()
        url = f"https://www.google.com/search?q={search_term}"
        webbrowser.open(url)
        response = f"Here are the search results for {search_term}"
    
    # Location queries
    elif any(word in query for word in ["where is", "show me", "locate", "find", "map of", "direction to", "how to get to"]):
        # Extract location from query
        location = ""
        if "where is" in query:
            location = query.replace("where is", "").strip()
        elif "show me" in query:
            location = query.replace("show me", "").strip()
        elif "locate" in query:
            location = query.replace("locate", "").strip()
        elif "find" in query:
            location = query.replace("find", "").strip()
        elif "map of" in query:
            location = query.replace("map of", "").strip()
        elif "direction to" in query:
            location = query.replace("direction to", "").strip()
        elif "how to get to" in query:
            location = query.replace("how to get to", "").strip()
        
        if location:
            response = show_location(location)
    
    # Entertainment
    elif "joke" in query:
        response = pyjokes.get_joke()
    
    elif "fact" in query or "tell me something interesting" in query:
        response = get_random_fact()
    
    # Notes functionality
    elif "take a note" in query or "make a note" in query or "write this down" in query:
        note_text = query.replace("take a note", "").replace("make a note", "").replace("write this down", "").strip()
        if note_text:
            response = take_note(note_text)
        else:
            speak("What would you like me to note down?")
            note_text = listen()
            if note_text:
                response = take_note(note_text)
            response = "No note was taken."
    
    elif "read my notes" in query or "show my notes" in query:
        response = read_notes()
    
    # Reminders
    elif "remind me" in query:
        # Try to extract time information
        reminder_text = query.replace("remind me", "").replace("to", "").strip()
        minutes = 5  # Default to 5 minutes
        
        # Check for time indicators
        time_indicators = ["in", "after"]
        for indicator in time_indicators:
            if indicator in reminder_text:
                parts = reminder_text.split(indicator)
                reminder_text = parts[0].strip()
                time_part = parts[1].strip()
                
                # Try to extract minutes
                if "minute" in time_part or "minutes" in time_part:
                    try:
                        time_str = time_part.split("minute")[0].strip()
                        if time_str.isdigit():
                            minutes = int(time_str)
                    except:
                        pass
        
        response = set_reminder(reminder_text, minutes)
    
    # News
    elif "news" in query or "headlines" in query:
        response = get_news()
    
    # Application control
    elif "open" in query:
        app_name = query.replace("open", "").strip()
        response = open_application(app_name)
    
    # Voice settings
    elif "change voice" in query or "switch voice" in query:
        response = change_voice()
    
    elif "change your name" in query or "call you" in query:
        speak("I'm Fusion, and that's my only name. How can I help you?")
        response = ""
    
    # Weather (placeholder for future implementation)
    elif "weather" in query:
        response = "I'm sorry, I need a weather API key to provide weather information."
    
    # Music playback
    elif query.startswith("play") and "music" not in query and "song" not in query:
        # Extract song name from query
        song_name = query.replace("play", "").strip()
        
        # Check if it's a song from a movie request
        if "from" in song_name and song_name.index("from") > 0:
            # This is already handled in play_youtube_music function
            response = play_youtube_music(song_name)
        elif song_name:
            response = play_youtube_music(song_name)
        else:
            speak("What song would you like me to play?")
            song_name = listen()
            if song_name:
                response = play_youtube_music(song_name)
            response = "No song was specified."
    
    # Generic music playback
    elif "play music" in query or "play song" in query:
        # Extract song name if provided
        song_name = query.replace("play music", "").replace("play song", "").strip()
        if song_name:
            response = play_youtube_music(song_name)
        else:
            # Play a default song or ask for a song
            speak("What song would you like me to play?")
            song_name = listen()
            if song_name:
                response = play_youtube_music(song_name)
            response = "No song was specified."
    
    elif "recommend music" in query or "music for" in query or "suggest music" in query:
        # Extract mood from query
        mood_keywords = ["happy", "sad", "relaxed", "energetic", "focused"]
        detected_mood = None
        
        for mood in mood_keywords:
            if mood in query:
                detected_mood = mood
                break
        
        if detected_mood:
            response = recommend_music(detected_mood)
        else:
            speak("What mood are you in? Happy, sad, relaxed, energetic, or focused?")
            mood_response = listen()
            if mood_response:
                response = recommend_music(mood_response)
            response = "I couldn't understand your mood."
    
    # Screenshot and screen reading
    elif "take a screenshot" in query or "capture screen" in query:
        response = take_screenshot()
    
    elif "read screen" in query or "read my screen" in query or "what's on my screen" in query:
        response = read_screen_text()
    
    # Translation
    elif "translate" in query:
        if "to" in query and query.index("to") > query.index("translate"):
            # Try to extract text and target language
            parts = query.split("to")
            text_part = parts[0].replace("translate", "").strip()
            lang_part = parts[1].strip()
            
            # Map common language names to codes
            lang_map = {
                "spanish": "es",
                "french": "fr",
                "german": "de",
                "italian": "it",
                "portuguese": "pt",
                "russian": "ru",
                "japanese": "ja",
                "chinese": "zh-cn",
                "hindi": "hi",
                "arabic": "ar"
            }
            
            lang_code = lang_map.get(lang_part.lower(), "es")  # Default to Spanish
            
            if text_part:
                response = translate_text(text_part, lang_code)
        
        # If we couldn't parse the query properly
        if not response:
            speak("What would you like me to translate?")
            text_to_translate = listen()
            if text_to_translate:
                speak("To what language? For example, say Spanish, French, etc.")
                target_lang = listen()
                if target_lang:
                    lang_map = {
                        "spanish": "es",
                        "french": "fr",
                        "german": "de",
                        "italian": "it",
                        "portuguese": "pt",
                        "russian": "ru",
                        "japanese": "ja",
                        "chinese": "zh-cn",
                        "hindi": "hi",
                        "arabic": "ar"
                    }
                    lang_code = lang_map.get(target_lang.lower(), "es")
                    response = translate_text(text_to_translate, lang_code)
            response = "Translation cancelled."
    
    # Currency conversion
    elif "convert currency" in query or "exchange rate" in query:
        try:
            # Try to extract amount and currencies
            amount = None
            from_currency = None
            to_currency = None
            
            # Look for digits
            words = query.split()
            for i, word in enumerate(words):
                if word.replace('.', '').isdigit():
                    amount = word
                    # Look for currency names/codes
                    if i > 0 and i < len(words) - 1:
                        from_currency = words[i+1]
                        # Look for "to" followed by currency
                        for j in range(i+2, len(words)):
                            if words[j] == "to" and j < len(words) - 1:
                                to_currency = words[j+1]
                                break
                    break
            
            if amount and from_currency and to_currency:
                response = convert_currency(amount, from_currency, to_currency)
        except:
            pass
        
        # If we couldn't parse the query properly
        if not response:
            speak("What amount would you like to convert?")
            amount_response = listen()
            if amount_response:
                speak("From which currency? (For example, USD, EUR, GBP)")
                from_currency = listen()
                if from_currency:
                    speak("To which currency? (For example, USD, EUR, GBP)")
                    to_currency = listen()
                    if to_currency:
                        try:
                            amount = ''.join(c for c in amount_response if c.isdigit() or c == '.')
                            response = convert_currency(amount, from_currency, to_currency)
                        except:
                            response = "I couldn't perform the currency conversion."
            response = "Currency conversion cancelled."
    
    # Smart home control
    elif any(device in query for device in ["lights", "thermostat", "tv", "fan", "door", "blinds"]):
        for device in ["lights", "thermostat", "tv", "fan", "door", "blinds"]:
            if device in query:
                actions = {
                    "lights": ["on", "off", "dim", "brighten"],
                    "thermostat": ["increase", "decrease", "set"],
                    "tv": ["on", "off", "channel", "volume"],
                    "fan": ["on", "off", "speed"],
                    "door": ["lock", "unlock"],
                    "blinds": ["open", "close"]
                }
                
                for action in actions.get(device, []):
                    if action in query:
                        response = control_smart_home(device, action)
                        break
                
                # If device found but no action specified
                if not response:
                    speak(f"What would you like to do with the {device}?")
                    action_response = listen()
                    if action_response:
                        for action in actions.get(device, []):
                            if action in action_response:
                                response = control_smart_home(device, action)
                                break
                    response = f"I'm not sure what you want me to do with the {device}."
                break
    
    # Health tips
    elif "health tip" in query or "wellness tip" in query:
        response = get_health_tip()
    
    # Motivational quotes
    elif "motivate me" in query or "inspiration" in query or "quote" in query:
        response = get_motivation_quote()
    
    # User settings
    elif "call me" in query:
        name = query.replace("call me", "").strip()
        if name:
            user_settings["username"] = name
            save_settings()
            response = f"I'll call you {name} from now on."
        response = "I didn't catch your name."
    
    # Exit commands - now handled in main function
    elif any(word in query for word in ["exit", "quit", "bye", "goodbye"]) and "fusion" not in query:
        response = f"To exit, please say 'goodbye fusion'"
    
    # Default response
    else:
        response = "I'm not sure how to help with that yet. Is there something else you'd like to know?"
    
    # Remember this conversation
    remember_conversation(query, response)
    
    return response

def main():
    """Main function to run the assistant"""
    print("Starting Fusion AI Assistant...")
    
    while True:
        print("Waiting for wake word 'Hey Fusion'...")
        
        # Listen for wake word
        query = listen()
        
        if "hey fusion" in query:
            # Wake word detected
            speak("Yes, I'm here.")
            greet()
            
            # Stay active until user says "goodbye fusion"
            while True:
                query = listen()
                
                # Check for exit command
                if "goodbye fusion" in query:
                    speak(f"Goodbye, {user_settings['username']}! Have a great day!")
                    exit()
                
                # Process the query if not empty
                if query:
                    response = get_response(query)
                    speak(response)

if __name__ == "__main__":
    main()
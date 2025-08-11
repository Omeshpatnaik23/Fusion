import json
import os
import datetime
import webbrowser

# Contacts file
CONTACTS_FILE = "fusion_contacts.json"

def load_contacts():
    """Load contacts from file"""
    if os.path.exists(CONTACTS_FILE):
        try:
            with open(CONTACTS_FILE, 'r') as f:
                return json.load(f)
        except:
            return []
    return []

def save_contacts(contacts):
    """Save contacts to file"""
    with open(CONTACTS_FILE, 'w') as f:
        json.dump(contacts, f)

def add_contact(name, phone="", email=""):
    """Add a new contact
    
    Args:
        name: Contact name
        phone: Phone number (optional)
        email: Email address (optional)
    
    Returns:
        Confirmation message
    """
    try:
        contacts = load_contacts()
        
        # Check if contact already exists
        for contact in contacts:
            if contact["name"].lower() == name.lower():
                return f"Contact '{name}' already exists. Use 'update contact' to modify it."
        
        # Add new contact
        contact = {
            "name": name,
            "phone": phone,
            "email": email,
            "created_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        contacts.append(contact)
        
        save_contacts(contacts)
        return f"Added contact '{name}' to your address book."
    except Exception as e:
        return f"Failed to add contact: {str(e)}"

def find_contact(name):
    """Find a contact by name
    
    Args:
        name: Contact name to search for
    
    Returns:
        Contact information or not found message
    """
    try:
        contacts = load_contacts()
        
        # Search for contact (case insensitive)
        for contact in contacts:
            if name.lower() in contact["name"].lower():
                result = f"Contact: {contact['name']}\n"
                if contact.get("phone"):
                    result += f"Phone: {contact['phone']}\n"
                if contact.get("email"):
                    result += f"Email: {contact['email']}\n"
                return result
        
        return f"Contact '{name}' not found in your address book."
    except Exception as e:
        return f"Failed to find contact: {str(e)}"

def list_contacts():
    """List all contacts
    
    Returns:
        List of all contacts
    """
    try:
        contacts = load_contacts()
        
        if not contacts:
            return "Your address book is empty."
        
        result = "Your contacts:\n\n"
        for i, contact in enumerate(contacts, 1):
            result += f"{i}. {contact['name']}"
            if contact.get("phone"):
                result += f" - {contact['phone']}"
            if contact.get("email"):
                result += f" - {contact['email']}"
            result += "\n"
        
        return result
    except Exception as e:
        return f"Failed to list contacts: {str(e)}"

def call_contact(name):
    """Simulate calling a contact (opens dialer)
    
    Args:
        name: Contact name
    
    Returns:
        Action message
    """
    try:
        contacts = load_contacts()
        
        # Find contact
        for contact in contacts:
            if name.lower() in contact["name"].lower():
                if contact.get("phone"):
                    # Open phone dialer (Windows)
                    webbrowser.open(f"tel:{contact['phone']}")
                    return f"Opening dialer to call {contact['name']} at {contact['phone']}."
                else:
                    return f"No phone number saved for {contact['name']}."
        
        return f"Contact '{name}' not found."
    except Exception as e:
        return f"Failed to call contact: {str(e)}"

def email_contact(name):
    """Open email to contact
    
    Args:
        name: Contact name
    
    Returns:
        Action message
    """
    try:
        contacts = load_contacts()
        
        # Find contact
        for contact in contacts:
            if name.lower() in contact["name"].lower():
                if contact.get("email"):
                    # Open email client
                    webbrowser.open(f"mailto:{contact['email']}")
                    return f"Opening email to {contact['name']} at {contact['email']}."
                else:
                    return f"No email address saved for {contact['name']}."
        
        return f"Contact '{name}' not found."
    except Exception as e:
        return f"Failed to email contact: {str(e)}"
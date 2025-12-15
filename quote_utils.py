import os
import json
from datetime import datetime

# --- Decorator ---
def announce(message):
    """Prints a message and logs it."""
    def decorator(func):
        def wrapper(*args, **kwargs):
            print(f"\n[INFO] {message}...") 
            # Log this event to the file
            log_event(f"Operation started: {message}")
            return func(*args, **kwargs)
        return wrapper
    return decorator

# --- Lambdas ---
fmt_quote = lambda q: f"✨ \"{q}\" ✨"
search_match = lambda quote, keyword: keyword.lower() in quote.lower()

# --- Validation Functions ---
def validate_menu_choice(choice, min_val, max_val):
    if choice.isdigit() and min_val <= int(choice) <= max_val:
        return True
    return False

def get_timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# --- NEW: Logging Function for quote_log.txt ---
def log_event(message):
    """Appends an event with a timestamp to quote_log.txt"""
    # ... (timestamp code) ...
    
    # Check that this line is correct (using "a" for append mode)
    with open("quote_log.txt", "a") as f: 
        f.write(log_event)
import random
import json
import os
# Import the new log_event function
from quote_utils import announce, fmt_quote, search_match, get_timestamp, log_event

class QuoteManager:
    def __init__(self, file_path="favorites.json"):
        self.file_path = file_path
        self.favorites = [] 
        self.quotes = [     
            "The best way to predict the future is to create it.",
            "Happiness depends upon ourselves.",
            "Code is like humor. When you have to explain it, it’s bad.",
            "Python is readable, powerful, and fun.",
            "Simplicity is the soul of efficiency.",
            "Do what you can, with what you have, where you are."
        ]
        self.load_favorites() 

    def get_random_quote(self):
        return random.choice(self.quotes)

    def add_to_favorites(self, quote):
        if any(f['quote'] == quote for f in self.favorites):
            print("⚠ This quote is already in your favorites!")
            return

        record = {
            "quote": quote,
            "added_on": get_timestamp()
        }
        self.favorites.append(record)
        print("✅ Added to favorites!")
        
        # LOGGING THE EVENT
        log_event(f"User added favorite: '{quote}'") 
        
        self.save_favorites() 

    def remove_favorite(self, index):
        if 0 <= index < len(self.favorites):
            removed = self.favorites.pop(index)
            print(f"❌ Removed: {removed['quote']}")
            
            # LOGGING THE EVENT
            log_event(f"User removed favorite: '{removed['quote']}'")
            
            self.save_favorites()
        else:
            print("⚠ Invalid index.")

    def search_favorites(self, keyword):
        print(f"\n🔍 Searching for '{keyword}':")
        found = False
        for fav in self.favorites:
            if search_match(fav['quote'], keyword):
                print(f"- {fav['quote']} (Added: {fav['added_on']})")
                found = True
        
        if not found:
            print("No matches found.")

    def show_favorites(self):
        if not self.favorites:
            print("\n📭 No favorites saved yet.")
        else:
            print("\n⭐ Your Favorite Quotes:")
            for i, fav in enumerate(self.favorites):
                print(f"{i + 1}. {fav['quote']} \n   [Date: {fav['added_on']}]")

    @announce("Saving favorites to file") 
    def save_favorites(self):
        try:
            with open(self.file_path, "w") as f:
                json.dump(self.favorites, f, indent=4)
            print("✔ Data saved successfully.")
        except IOError as e:
            print(f"⚠ Error saving file: {e}")
            log_event(f"Error saving favorites: {e}")

    @announce("Loading favorites from file") 
    def load_favorites(self):
        if not os.path.exists(self.file_path):
            log_event("New session started. No previous favorites file found.")
            return 

        try:
            with open(self.file_path, "r") as f:
                data = json.load(f)
                if isinstance(data, list):
                    self.favorites = data
            log_event("Favorites loaded successfully.")
        except (IOError, json.JSONDecodeError):
            print("⚠ Could not load previous favorites.")
            log_event("Error loading favorites file.")
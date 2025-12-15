from quote_manager import QuoteManager
from quote_utils import validate_menu_choice, fmt_quote

def main():
    # Initialize the manager 
    manager = QuoteManager("favorites.json")
    
    current_quote = manager.get_random_quote()
    
    while True:
        print("\n" + "="*40)
        print(" 📢 RANDOM QUOTE GENERATOR ")
        print("="*40)
        # Display the current random quote nicely 
        print(f"\n{fmt_quote(current_quote)}\n") 
        
        print("1. 🎲 Next Random Quote")
        print("2. ❤ Add to Favorites")
        print("3. 📜 View Favorites")
        print("4. 🗑 Remove a Favorite")
        print("5. 🔍 Search Favorites")
        print("6. 🚪 Exit")
        
        choice = input("\nEnter choice (1-6): ")

        # Validate input [cite: 28]
        if not validate_menu_choice(choice, 1, 6):
            print("⚠ Invalid choice. Please enter a number between 1 and 6.")
            continue

        choice = int(choice)

        if choice == 1:
            # Get a new random quote
            current_quote = manager.get_random_quote()
        
        elif choice == 2:
            # Save current quote to favorites [cite: 15]
            manager.add_to_favorites(current_quote)
            
        elif choice == 3:
            # Show all favorites [cite: 16]
            manager.show_favorites()
            
        elif choice == 4:
            # Remove a favorite [cite: 17]
            manager.show_favorites()
            if manager.favorites:
                idx = input("Enter the number to remove: ")
                if idx.isdigit():
                    # Convert 1-based user input to 0-based index
                    manager.remove_favorite(int(idx) - 1)
                else:
                    print("⚠ Please enter a valid number.")

        elif choice == 5:
            # Search favorites [cite: 18]
            keyword = input("Enter keyword to search: ")
            manager.search_favorites(keyword)
            
        elif choice == 6:
            print("Goodbye! Keep coding! 👋")
            break

if __name__ == "__main__":
    main()
# Emoji Feedback Collector

def display_menu():
    print("Please provide your feedback using emojis:")
    print("1. 😃 - Happy")
    print("2. 😐 - Neutral")
    print("3. 😠 - Unhappy")
    print("4. ❌ - Exit and Show Summary")

def collect_feedback():
    feedback_data = {"😃": 0, "😐": 0, "😠": 0}
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == '1':
            feedback_data["😃"] += 1
            print("You selected: 😃 - Thank you!")
        elif choice == '2':
            feedback_data["😐"] += 1
            print("You selected: 😐 - Got it!")
        elif choice == '3':
            feedback_data["😠"] += 1
            print("You selected: 😠 - Sorry to hear that!")
        elif choice == '4':
            print("\n📊 Feedback Summary:")
            for emoji, count in feedback_data.items():
                print(f"{emoji}: {count}")
            break
        else:
            print("Invalid input! Please enter 1-4.\n")

# Run the feedback collector
collect_feedback()

import json
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "tea_data.json")
TEA_COST = 20
FACULTY = ["Nikunj", "Hardik", "Krunal", "Dhruv"]

def load_data():
    # If no data file exists, initialize everyone with 500
    if not os.path.exists(DATA_FILE):
        return {
            "balances": {"Nikunj": 500, "Hardik": 500, "Krunal": 500, "Dhruv": 500},
            "history": []
        }
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)

def view_balances(data):
    print("\n--- Current Balances ---")
    for person, balance in data["balances"].items():
        print(f"{person}: Rs. {balance}")
    print("------------------------\n")

def order_tea(data):
    print("\nWho is having tea today? (Type 'y' for yes, 'n' for no)")
    drinkers = []
    for person in FACULTY:
        choice = input(f"{person}? (y/n): ").strip().lower()
        if choice == 'y':
            drinkers.append(person)
    
    if not drinkers:
        print("No tea ordered today.\n")
        return

    # Record the date and time
    date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Deduct funds
    for person in drinkers:
        data["balances"][person] -= TEA_COST
    
    # Save to history
    data["history"].append({
        "date": date_str,
        "drinkers": drinkers,
        "cost_per_person": TEA_COST,
        "total_cost": TEA_COST * len(drinkers)
    })
    
    print(f"\n✅ Tea ordered for: {', '.join(drinkers)}")
    print(f"💸 Rs. {TEA_COST} deducted from each of their balances.\n")
    save_data(data)

def view_history(data):
    print("\n--- Order History ---")
    if not data["history"]:
        print("No tracking history available yet.")
    for entry in data["history"]:
        drinkers_str = ', '.join(entry['drinkers'])
        print(f"📅 {entry['date']} | ☕ {drinkers_str} | Total: Rs. {entry['total_cost']}")
    print("---------------------\n")

def add_funds(data):
    print("\n--- Add Funds ---")
    print("Who is adding funds?")
    for idx, person in enumerate(FACULTY, 1):
        print(f"{idx}. {person}")
    
    choice = input("Select a number (1-4) or 'q' to cancel: ").strip()
    if choice in ['1', '2', '3', '4']:
        person = FACULTY[int(choice) - 1]
        try:
            amount = int(input(f"How much is {person} adding? Rs. ").strip())
            data["balances"][person] += amount
            print(f"\n✅ Added Rs. {amount} to {person}'s balance. New balance: Rs. {data['balances'][person]}")
            
            # Record it in history
            date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            data["history"].append({
                "date": date_str,
                "action": "Add Funds",
                "person": person,
                "amount": amount
            })
            save_data(data)
        except ValueError:
            print("Invalid amount entered. Returning to menu.")
    else:
        print("Cancelled.")

def login():
    print("========================================")
    print("          🔐 Security Login 🔐          ")
    print("========================================")
    while True:
        username = input("Username: ").strip().capitalize()
        if username not in FACULTY:
            print("Unknown user. Please enter a valid faculty name.")
            continue
            
        password = input("Password: ").strip()
        if password == "Admin@123":
            print(f"\nWelcome, {username}! Login successful.\n")
            return username
        else:
            print("Incorrect password. Please try again.\n")

def main():
    active_user = login()
    
    print("========================================")
    print("  ☕ Welcome to Nikunj's Tea Tracker ☕ ")
    print("========================================")
    print(f"Info: Everyone's starting balance is Rs. 500. Tea costs Rs. {TEA_COST}.")
    
    data = load_data()
    
    while True:
        print("1. 💰 View Balances")
        print("2. ☕ Order Tea")
        print("3. 📜 View History")
        print("4. ➕ Add Funds")
        print("5. 🚪 Exit")
        
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == '1':
            view_balances(data)
        elif choice == '2':
            order_tea(data)
        elif choice == '3':
            view_history(data)
        elif choice == '4':
            add_funds(data)
        elif choice == '5':
            print("Exiting. Have a great day!")
            break
        else:
            print("Invalid choice. Please try again.\n")

if __name__ == "__main__":
    main()

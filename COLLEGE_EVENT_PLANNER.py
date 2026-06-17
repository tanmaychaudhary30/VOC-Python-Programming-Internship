#COLLEGE EVENT PLANNER#
import os

# File where events are saved
FILE_NAME = "events.txt"

# This function loads events from the file
def load_events():
    events = []
    if os.path.exists(FILE_NAME):
        file = open(FILE_NAME, "r")
        for line in file:
            line = line.strip()
            if line != "":
                parts = line.split("|")
                if len(parts) == 5:
                    event = {
                        "name":     parts[0],
                        "date":     parts[1],
                        "time":     parts[2],
                        "venue":    parts[3],
                        "category": parts[4]
                    }
                    events.append(event)
        file.close()
    return events

# This function saves all events to the file
def save_events(events):
    file = open(FILE_NAME, "w")
    for e in events:
        line = e["name"] + "|" + e["date"] + "|" + e["time"] + "|" + e["venue"] + "|" + e["category"]
        file.write(line + "\n")
    file.close()

# This function adds a new event
def add_event(events):
    print("\n___Add New Event___")
    name     = input("Event Name     : ")
    date     = input("Date (DD/MM/YY): ")
    time     = input("Time (e.g. 3pm): ")
    venue    = input("Venue          : ")
    print("Categories: Fest, Sports, Workshop, Seminar, Other")
    category = input("Category       : ")

    event = {
        "name":     name,
        "date":     date,
        "time":     time,
        "venue":    venue,
        "category": category
    }

    events.append(event)
    save_events(events)
    print("\n Event added successfully!")

# This function shows all events
def view_events(events):
    print("\n___All Events___")
    if len(events) == 0:
        print("No events found.")
        return

    count = 1
    for e in events:
        print("\n Event #" + str(count))
        print("  Name     : " + e["name"])
        print("  Date     : " + e["date"])
        print("  Time     : " + e["time"])
        print("  Venue    : " + e["venue"])
        print("  Category : " + e["category"])
        count = count + 1

# This function searches events by name or category
def search_events(events):
    print("\n___Search Events___")
    keyword = input("Enter name or category to search: ").lower()

    found = []
    for e in events:
        if keyword in e["name"].lower() or keyword in e["category"].lower():
            found.append(e)

    if len(found) == 0:
        print("No events found for: " + keyword)
    else:
        print("\nFound " + str(len(found)) + " result(s):")
        count = 1
        for e in found:
            print("\n Result #" + str(count))
            print("  Name     : " + e["name"])
            print("  Date     : " + e["date"])
            print("  Time     : " + e["time"])
            print("  Venue    : " + e["venue"])
            print("  Category : " + e["category"])
            count = count + 1

# This function deletes an event by number
def delete_event(events):
    print("\n___Delete Event___")
    if len(events) == 0:
        print("No events to delete.")
        return

    view_events(events)
    choice = input("\nEnter event number to delete: ")

    if choice.isdigit():
        index = int(choice) - 1
        if index >= 0 and index < len(events):
            removed = events[index]
            events.pop(index)
            save_events(events)
            print("\n Deleted: " + removed["name"])
        else:
            print("Invalid number.")
    else:
        print("Please enter a valid number.")

# This function shows the main menu
def show_menu():
    print("\n_________________________________")
    print("   College Event Planner")
    print("_________________________________")
    print("1. Add Event")
    print("2. View All Events")
    print("3. Search Events")
    print("4. Delete Event")
    print("5. Exit")
    print("_________________________________")

# ── Main program starts here ──
print("Hi, this is College Event Planner!")
events = load_events()

while True:
    show_menu()
    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        add_event(events)
    elif choice == "2":
        view_events(events)
    elif choice == "3":
        search_events(events)
    elif choice == "4":
        delete_event(events)
    elif choice == "5":
        print("\nEND!")
        break
    else:
        print("Invalid choice. Please enter 1 to 5.")
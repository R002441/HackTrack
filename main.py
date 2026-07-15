# Imports
import os
import json

# Environment config
HT_VERSION = "0.1"
AUTHOR = "Evan P"
EVENT_INFO_FILENAME = "data/event_info.json"

# Variables
menu_error_header = ""
event_name = ""

# Database stuff
def does_event_info_file_exist():
    if os.path.exists(EVENT_INFO_FILENAME):
        return True
    else:
        return False
    
def read_event_info():
    if not os.path.exists(EVENT_INFO_FILENAME):
        return []
    with open(EVENT_INFO_FILENAME, "r") as file:
        return json.load(file)
    
def write_event_info(info):
    with open(EVENT_INFO_FILENAME, "w") as file:
        json.dump(info, file, indent=2)

# Subroutines / routines
def print_ascii_logo(page_name):
    print(f"""
░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
░█░█░█▀█░█▀▀░█░█░▀█▀░█▀▄░█▀█░█▀▀░█░█░
░█▀█░█▀█░█░░░█▀▄░░█░░█▀▄░█▀█░█░░░█▀▄░
░▀░▀░▀░▀░▀▀▀░▀░▀░░▀░░▀░▀░▀░▀░▀▀▀░▀░▀░
░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
HackTrack v{HT_VERSION} by {AUTHOR}
{page_name}

─────────────────────────────────────
          """)
    
def menu_header(page_name):
    global menu_error_header

    os.system('cls' if os.name == 'nt' else 'clear') # clear terminal
    print_ascii_logo(page_name) # ooh fancy

    if menu_error_header != "":
        print(f"{menu_error_header}\n")
        menu_error_header = ""

# ----- Menus -----

def main_menu():
    global menu_error_header

    menu_header("Main menu") # ooh fancy
    
    print("1) Event setup")
    print("2) Team setup")
    print("3) Event overview")
    print("4) HackTrack config")
    print("5) Exit HackTrack")

    selected_menu_option = input("\nSelect an option.\n> ")
    # go to selected option
    if selected_menu_option == "1":
        event_setup_menu()
    else:
        menu_error_header = "Invalid option!"
        main_menu()


def event_setup_menu():
    global event_name
    global menu_error_header
    menu_header("Event setup")

    if does_event_info_file_exist():
        event_info = read_event_info()

        print("Event info file exists!")
        print("") # blank line for spacing
        print(f"Event name: {event_info["event_name"]}")
        print(f"Event location: {event_info["event_location"]}")
        print(f"Organiser name(s): {event_info["organiser_names"]}")
        print("") # blank line for spacing

        print("1) Set event name")
        print("2) Set event location")
        print("3) Set organiser name(s)")
        print("4) Back to main menu")

        selected_menu_option = input("\nSelect an option.\n> ")
        # go to selected option
        if selected_menu_option == "1":
            new_event_name = input("Enter a new event name.\n> ")
        if selected_menu_option == "4":
            main_menu()
        else:
            menu_error_header = "Invalid option!"
            event_setup_menu()


if __name__ == "__main__":
    main_menu()
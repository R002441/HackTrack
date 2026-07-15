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
def initialise_data_files():
    os.makedirs("data", exist_ok=True)

    if not os.path.exists(EVENT_INFO_FILENAME):
        default_event_info = {
            "event_name": "",
            "event_location": "",
            "organiser_names": ""
        }

        with open(EVENT_INFO_FILENAME, "w", encoding="utf-8") as file:
            json.dump(default_event_info, file, indent=4)

def does_event_info_file_exist():
    if os.path.exists(EVENT_INFO_FILENAME):
        return True
    else:
        return False
    
def read_event_info():
    if not os.path.exists(EVENT_INFO_FILENAME):
        return []
    with open(EVENT_INFO_FILENAME, "r") as file:
        return json.load(file) # read json file
    
def write_event_info(info):
    with open(EVENT_INFO_FILENAME, "w") as file:
        json.dump(info, file, indent=2) # write back into json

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

def change_event_name(new_name=""):
    event_info = read_event_info()
    if new_name != "":
        event_info['event_name'] = new_name
        write_event_info(event_info)
    else:
        new_event_name = input("Enter a new event name.\n> ")
        event_info['event_name'] = new_event_name
        write_event_info(event_info)

def change_event_location(new_location=""):
    event_info = read_event_info()
    if new_location != "":
        event_info['event_location'] = new_location
        write_event_info(event_info)
    else:
        new_event_location = input("Enter a new event location.\n> ")
        event_info['event_location'] = new_event_location
        write_event_info(event_info)

def change_organiser_names(new_names=""):
    event_info = read_event_info()
    if new_names != "":
        event_info['organiser_names'] = new_names
        write_event_info(event_info)
    else:
        new_organiser_names = input("Enter the organiser name(s).\n> ")
        event_info['organiser_names'] = new_organiser_names
        write_event_info(event_info)


# ----- Menus -----

def main_menu():
    global menu_error_header # let it use a global var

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
        event_info = read_event_info() # get event info from json file

        print(f"Event name: {event_info.get('event_name', 'Not set')}")
        print(f"Event location: {event_info.get('event_location', 'Not set')}")
        print(f"Organiser name(s): {event_info.get('organiser_names', 'Not set')}")
        print("") # blank line for spacing

        print("1) Set event name")
        print("2) Set event location")
        print("3) Set organiser name(s)")
        print("4) Back to main menu")

        selected_menu_option = input("\nSelect an option.\n> ")
        # go to selected option
        if selected_menu_option == "1":
            change_event_name()
            menu_error_header = "Changed event name!"
            event_setup_menu() # restart menu after change
        elif selected_menu_option == "2":
            change_event_location()
            menu_error_header = "Changed event location!"
            event_setup_menu() # restart menu after change
        elif selected_menu_option == "3":
            change_organiser_names()
            menu_error_header = "Changed organiser name(s)!"
            event_setup_menu() # restart menu after change
        elif selected_menu_option == "4":
            main_menu()
        else:
            menu_error_header = "Invalid option!"
            event_setup_menu()


if __name__ == "__main__":
    initialise_data_files() # if json files are missing, create them
    main_menu()
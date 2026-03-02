# Homework 8, Task 4
#
# This script implements a helper bot that stores phone contacts. 
# Contacts are stored in a dictionary in the format "name": "phone".
# The bot is launched and prompted via the command line interface.
#
# We reused bot from previous homework, but added decorators for error handling

from functools import wraps

# Add a decorator function to handle ValueError, KeyError, and IndexError
def input_error(function):
    # Wrap received function to preserve its metadata
    @wraps(function)
    def inner(*args, **kwargs):
        # Call received function
        try:
            return function(*args, **kwargs)
        # Handle ValueError
        except ValueError:
            return f"Invalid arguments. You should provide correct name (and phone, if you want add or change the contact)."
        # Handle KeyError
        except KeyError:
            return "Requested contact does not exist."
        # Handle IndexError
        except IndexError:
            return "Not enough arguments for this command."
    # Return inner function
    return inner

# This function parse user input from CLI
# We do not use decorator, instead we check for empty input in the function itself 
# to avoid ambiguity in error handling
def parse_input(user_input: str):
    # Separate user's command (e.g., add contact) and provided arguments (name, phone)
    chunks = user_input.split()

    # Check that input is not empty, return empty command and args if empty input
    if not chunks:
        return "", []

    # Assign command and args from chunks
    cmd, *args = chunks
    # For command, strip unnecessary characters and convert to lowercase to compare 
    # command with predefined
    return cmd.strip().lower(), args

@input_error
# This function adds new contact to dictionary. It uses decorator for error handling
def add_contact(args: list, contacts: dict):    
    # Assign name and phone and add to dict new contact
    name, phone = args
    contacts[name] = phone
    return f"Contact {name} added with phone number {phone}."

@input_error
# This function changes phone number for existing contact. It uses decorator for error handling
def change_contact(args: list, contacts: dict):
    # Assign new phone number to contact
    name, phone = args
    if name in contacts:
        contacts[name] = phone
    else:
        return f"Contact {name} does not exist."
    return f"Contact {name} successfully changed. New phone number is {phone}."

@input_error
# This function return phone number of selected contact. It uses decorator for error handling
def show_number(args: list, contacts: dict):
    # Assign name from args
    name, = args    
    # Return phone number
    return f"User {name} has phone number {contacts[name]}."

@input_error
# This function returns all contacts in dict, line by line. It uses decorator for error handling
def all_numbers(contacts: dict):
    # Generate lines for each contact
    lines = [f"User {name} has phone number {phone}." for name, phone in contacts.items()]

    # Join lines to single string and return it (by condition we can print only in main())
    return "\n".join(lines)

# Main function, processes user's input, defines commands and prints responses to console
def main():
    # Create empty dict for contacts
    contacts = {}

    # Print greetings
    print("Welcome to the assistant bot!")

    # Wait for user's input
    while True:
        user_input = input("Enter a command: ")

        # Parse user's input to separate command and arguments
        command, args = parse_input(user_input)

        # Define commands to exit from bot
        if command in ["close", "exit"]:
            print("Good bye!")
            break

        # Just placeholder
        elif command == "hello":
            print("How can I help you?")
        # Add contact to dict, print added contact
        elif command == "add":
            print(add_contact(args, contacts))
        # Change existing contact , print it
        elif command == "change":
            print(change_contact(args, contacts))
        # Show phone number for given name
        elif command == "phone":
            print(show_number(args, contacts))
        # Show all contacts from dict
        elif command == "all":
            print(all_numbers(contacts))
        # Warn about invalid command
        else:
            print("Invalid command.")

# This code executes main() function if script is launched from command line
if __name__ == "__main__":
    main()

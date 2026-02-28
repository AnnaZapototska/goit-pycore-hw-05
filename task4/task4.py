# Task 4

#function to handle
def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)

        except ValueError:
            return "Enter the argument for the command."

        except KeyError:
            return "Contact does not exist."

        except IndexError:
            return "Enter user name."

    return inner


def parse_input(user_input):
    parts = user_input.strip().split()
    # If user enters nothing, return empty command and empty args
    if not parts:
        return "", []
    
    # First word is the command, rest are arguments
    cmd = parts[0].lower()
    args = parts[1:]

    return cmd, args

#Greet the bot
@input_error
def hello_command(args, contacts):
    print("How can I help you?")

# Add a new contact with the given username and phone number
@input_error
def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact added."

# Update the phone number of an existing contact
@input_error
def change_command(args, contacts):
    name, phone = args
    if name not in contacts:
        raise KeyError
   
    contacts[name] = phone
    return f"Contact updated: {name} -> {phone}"

# Show the phone number for the specified contact
@input_error
def phone_command(args, contacts):
    name = args[0]
    return contacts[name]

# Display all saved contacts with phone numbers
@input_error
def all_command(args, contacts):
    if not contacts:
        raise KeyError

    result = ""
    for name, phone in contacts.items():
        result += f"{name}: {phone}\n"

    return result.strip()

# Exit the bot
@input_error
def close_command(args, contacts):
    return "Good bye!"

# For invalid commands
@input_error
def invalid_command(args, contacts):
    return "Invalid command."


def main():

    contacts = {}

    #show avaiable commands first
    print("Welcome to the assistant bot!")
    print("Available commands: hello, add, change, phone, all, exit / close")
    print()

    while True:
        user_input = input("Enter a command: ")

        command, args = parse_input(user_input)

        command_action = COMMANDS.get(command, invalid_command)

        result = command_action(args, contacts)
        print(result)

        if command in ["exit", "close"]:
            break

#add commands mapping to easier execution
COMMANDS = {
    "hello": hello_command,
    "add": add_contact,
    "change": change_command,
    "phone": phone_command,
    "all": all_command,
    "exit": close_command,
    "close": close_command
}

if __name__ == "__main__":
    main()
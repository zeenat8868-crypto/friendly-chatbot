import datetime
import random

def greet_user(name):
    """Return a greeting for the user."""
    return f"Hello, {name}! Welcome to FriendlyChatBot."

def get_time():
    """Return the current time as a formatted string."""
    now = datetime.datetime.now()
    return now.strftime("Current time is %H:%M:%S")

def tell_joke():
    """Return a random joke from a predefined list."""
    jokes = [
        "Why did the computer go to the doctor? Because it caught a virus!",
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "Why did the Python programmer stay calm? Because he had try and except!"
    ]
    return random.choice(jokes)

def how_are_you():
    """Return a friendly response about bot's status."""
    responses = [
        "I'm doing great, thank you for asking!",
        "All systems are running smoothly!",
        "Feeling chatty today! How about you?"
    ]
    return random.choice(responses)

def main():
    """Main function to run the chatbot."""
    print("Welcome to FriendlyChatBot! Type 'exit' to quit.")
    name = input("What's your name? ")
    print(greet_user(name))

    while True:
        user_input = input("You: ").lower()

        if user_input == "exit":
            print("Goodbye! Have a great day!")
            break
        elif "time" in user_input:
            print(get_time())
        elif "joke" in user_input:
            print(tell_joke())
        elif "hello" in user_input or "hi" in user_input:
            print(f"Hello again, {name}!")
        elif "how are you" in user_input:
            print(how_are_you())
        else:
            print("Sorry, I don't understand that. Try 'time', 'joke', or 'how are you'.")

if __name__ == "__main__":
    main()

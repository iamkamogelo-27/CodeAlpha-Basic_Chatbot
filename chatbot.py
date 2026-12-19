# CodeAlpha Task 4: Basic Chatbot
# A rule-based chatbot that greets you, answers simple questions,
# tells jokes, and says goodbye. Type "help" to see what it understands.

import random

# Phrases the bot understands, grouped by topic.
# Several different phrases can trigger the same topic.
topics = {
    "greetings": ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"],
    "wellbeing_check": ["how are you", "how are you doing", "how do you do", "whats up", "what's up"],
    "user_wellbeing": ["i am fine", "i'm fine", "i am good", "i'm good", "i am well", "i'm well"],
    "thanks": ["thanks", "thank you", "thank you so much"],
    "bot_name": ["what is your name", "whats your name", "what's your name", "who are you"],
    "user_name": ["what is my name", "whats my name", "what's my name", "who am i"],
    "joke": ["joke", "tell me a joke", "make me laugh"],
    "goodbye": ["bye", "goodbye", "quit", "stop", "leave", "exit"],
}

# The bot picks one reply at random from each list, so it does not repeat itself
replies = {
    "greetings": ["Hi!", "Hello!", "Hey there, nice to see you!"],
    "wellbeing_check": ["I'm fine, thanks! How are you?", "Doing great, thanks for asking! And you?"],
    "user_wellbeing": ["That's good to hear!", "Great, I'm glad you're doing well!"],
    "thanks": ["You're welcome!", "Anytime!", "Happy to help!"],
}

jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "There are 10 types of people: those who understand binary and those who don't.",
    "A SQL query walks into a bar, walks up to two tables and asks: Can I join you?",
]


def clean_input(text):
    """Make the user's text easy to compare: lowercase, no extra spaces, no punctuation."""
    text = text.lower().strip()
    for symbol in "?!.,":
        text = text.replace(symbol, "")
    return text


def get_reply(message, bot_name, user_name):
    """Return the bot's reply for a cleaned message."""
    if message in topics["greetings"]:
        return random.choice(replies["greetings"])
    elif message in topics["wellbeing_check"]:
        return random.choice(replies["wellbeing_check"])
    elif message in topics["user_wellbeing"]:
        return random.choice(replies["user_wellbeing"])
    elif message in topics["thanks"]:
        return random.choice(replies["thanks"])
    elif message in topics["bot_name"]:
        return f"My name is {bot_name}."
    elif message in topics["user_name"]:
        return f"Your name is {user_name}."
    elif message in topics["joke"]:
        return random.choice(jokes)
    else:
        return "Sorry, I don't understand. Type help to see what I can do."


def show_help(bot_name):
    """Print every topic with the phrases the bot understands."""
    print(f"{bot_name}: You can say things like:")
    for topic, phrases in topics.items():
        print("-", topic.replace("_", " "), ":", ", ".join(phrases))


# ---- Main program ----
bot_name = input("Bot: Give me a name... ").strip()
if bot_name == "":
    bot_name = "Bot"            # default name if nothing was typed

user_name = input(f"{bot_name}: What is your name? ").strip()
if user_name == "":
    user_name = "Friend"        # default name if nothing was typed

print(f"{bot_name}: Nice to meet you, {user_name}! Start by greeting me, or type help.")

while True:                     # the conversation loop
    user = clean_input(input(f"{user_name}: "))

    if user == "":
        print(f"{bot_name}: Please type something.")
    elif user in topics["goodbye"]:
        print(f"{bot_name}: Goodbye, see you soon!")
        break                   # leave the loop and end the program
    elif user == "help":
        show_help(bot_name)
    else:
        print(f"{bot_name}: {get_reply(user, bot_name, user_name)}")

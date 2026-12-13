# CodeAlpha Task 4: Basic Chatbot
# A rule-based chatbot that greets the user, answers "how are you"
# and says goodbye. Type "help" while chatting to see what it understands.

# Let the user name the bot, then ask for the user's own name
chatbot_name = input("Bot: Give me a name! ").strip()
user_name = input(f"{chatbot_name}: What is your name? ").strip()

# Phrases the bot understands, grouped by topic.
# Several phrases can trigger the same reply.
topics = {
    "greetings": ["hello", "hi", "hey"],
    "wellbeing_check": ["how are you", "how are you doing", "how do you do"],
    "user_wellbeing": ["i am well", "i am good", "i am fine"],
    "ending_chat": ["stop", "bye", "quit", "leave"],
}

print(f"{chatbot_name} is a great name!")
print(f"{user_name}, start by greeting {chatbot_name}. Type help to see what it understands.")

# Conversation loop: keeps running until the user says goodbye
while True:
    # lower() ignores capitals, strip() removes extra spaces, replace() removes "?"
    user = input(f"{user_name}: ").lower().strip().replace("?", "")

    if user in topics["greetings"]:  # any greeting phrase
        print(f"{chatbot_name}: Hi!")

    elif user in topics["wellbeing_check"]:  # user asks how the bot is
        print(f"{chatbot_name}: I'm fine, thanks! How are you?")

    elif user in topics["user_wellbeing"]:  # user says how they feel
        print(f"{chatbot_name}: Good to hear!")

    elif user == "help":  # list every phrase the bot understands
        print(f"{chatbot_name}: You can say:")
        for topic, phrases in topics.items():
            print("-", topic.replace("_", " "), ":", ", ".join(phrases))

    elif user in topics["ending_chat"]:  # end the conversation
        print(f"{chatbot_name}: Goodbye, talk again later!")
        break  # exit the loop and stop the program

    else:  # nothing matched, so guide the user to help
        print(f"{chatbot_name}: Sorry, I do not understand.")
        print(f"{chatbot_name}: Type help for assistance.")

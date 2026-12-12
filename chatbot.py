print("Chatbot: This is a basic chatbot, start your conversation with a greeting!")
greeting = "hello"
wellbeing = "how are you"
leaving = "bye"

while True:
    user = input("You: ").lower().strip()
    if user == greeting:
        print("Chatbot: Hi")
        
    elif user == wellbeing:
        print("Chatbot: I'm fine, thanks")
        
    elif user == leaving:
        print("Chatbot: Goodbye, see you soon!")
        break
        
    else:
        print("Chatbot: Sorry I do not understand")
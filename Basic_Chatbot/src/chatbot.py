def get_reply(user_input):
    
    user_input = user_input.lower()  
    if user_input == "hello":
        return "Hi!"
    elif user_input == "how are you":
        return "I'm fine, thanks!"
    elif user_input == "bye":
        return "Goodbye!"
    else:
        return "I don't understand."

print("Welcome to the Chatbot! Type 'bye' to exit.")

while True:
    message = input("You: ")
    reply = get_reply(message)
    print("Bot:", reply)
    
    if message.lower() == "bye":
        break

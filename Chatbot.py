import random

responses = {
    "hi": ["Hello! Welcome to our support 😊", "Hi there! How can I assist you today?"],
    "hello": ["Hi! How can I help you today?", "Hello! Need any assistance?"],
    "hours": ["We’re open from 9 AM to 9 PM, Monday to Saturday."],
    "location": ["We are located at MG Road, Bengaluru."],
    "price": ["Our prices vary by product — could you tell me which one you’re asking about?"],
    "contact": ["You can reach us at support@example.com or call 123-456-7890."],
    "thank you": ["You're welcome!", "Glad to help 😊", "Anytime!"],
    "bye": ["Goodbye! Have a great day!", "See you soon 👋"]
}

def get_response(user_input):
    user_input = user_input.lower()
    for key in responses:
        if key in user_input:
            return random.choice(responses[key])
    return "I'm sorry, I didn’t understand that. Could you rephrase?"

print("🤖 Customer Support Bot: Hello! How can I help you today?")
while True:
    user = input("You: ")
    if user.lower() in ["bye", "exit", "quit"]:
        print("🤖 Bot: Goodbye! 👋 Have a nice day.")
        break
    print("🤖 Bot:", get_response(user))

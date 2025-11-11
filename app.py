from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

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

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    bot_reply = get_response(user_message)
    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)

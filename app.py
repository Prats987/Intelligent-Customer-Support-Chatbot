"""
Intelligent Customer Support Chatbot - Flask Backend
"""

import os
from flask import Flask, render_template, request, jsonify
from chatbot import Chatbot

app = Flask(__name__)

INTENTS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "intents.json")
chatbot = Chatbot(intents_path=INTENTS_PATH)


@app.route("/")
def index():
    """Serve the chat interface."""
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    """Handle chat messages and return bot response."""
    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid request"}), 400

    user_message = data.get("message", "").strip()
    if not user_message:
        return jsonify({"response": "Please type a message so I can help you."})

    response = chatbot.get_response(user_message)
    return jsonify({"response": response})


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000, load_dotenv=False)

import requests
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_URL = os.getenv("API_URL")
MODEL = os.getenv("MODEL")

app = Flask(__name__)

# === Chat Function ===
def get_ai_response(user_input):
    headers = {
        "Authorization": f"Bearer {API_KEY}",  # TODO: Use your API key
        "Content-Type": "application/json"
    }

    data = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": user_input}
        ]
    }

    try:
        # Send the POST request to the Groq API
        response = requests.post(API_URL, headers=headers, json=data)  # TODO: Complete this line
        response.raise_for_status()  # Ensure no HTTP errors
        result = response.json()  # TODO: Extract JSON content
        return result["choices"][0]["message"]["content"]  # TODO: Get AI's message
    except Exception as e:
        return f"Error: {e}"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message")
    reply = get_ai_response(user_input)
    return jsonify({"reply": reply})

# === Main Chat Loop ===
# if __name__ == "__main__":
#     print("🤖 Welcome to your Groq-powered AI chatbot! Type 'exit' to quit.")
#     while True:
#         user_input = input("\nYou: ")
#         if user_input.lower() in ["exit", "quit"]:
#             print("Goodbye! 👋")
#             break
#         reply = get_ai_response(user_input)
#         print("AI:", reply)
if __name__ == "__main__":
    app.run(debug=True)
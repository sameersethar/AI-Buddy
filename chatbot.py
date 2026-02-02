from flask import Flask, request, jsonify, send_from_directory
from groq import Groq

app = Flask(__name__)

client = Groq(api_key="You_API_Key")
messages = []

@app.route("/")
def home():
    return send_from_directory(".", "index.html")

@app.route("/style.css")
def css():
    return send_from_directory(".", "style.css")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"]

    messages.append({"role": "user", "content": user_message})

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=messages
    )

    bot_reply = response.choices[0].message.content
    messages.append({"role": "assistant", "content": bot_reply})

    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)


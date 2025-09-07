import logging
from flask import Flask, render_template, request, jsonify

logging.basicConfig(filename='chat_log.txt', level=logging.INFO, format='%(asctime)s %(message)s')
app = Flask(__name__)
conversation_history = []

@app.route("/")
def home():
    return render_template("index.html", history=conversation_history)

@app.route("/ask", methods=["POST"])
def ask():
    user_input = request.form.get("question", "").strip()
    if not user_input:
        return jsonify({"answer": "Please type a question."})
    answer = f"(demo) You said: {user_input}"
    conversation_history.append({"user": user_input, "bot": answer})
    logging.info(f"User: {user_input} | Bot: {answer}")
    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)

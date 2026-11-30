from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"status": "EduSmart Backend Connected"})

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json(silent=True) or {}
    question = data.get("question", "").strip()

    if not question:
        return jsonify({"error": "Question required"}), 400

    return jsonify({
        "reply": "Backend received: " + question
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

 
import os
from flask import Flask, request, jsonify
from google import genai

app = Flask(__name__)

API_KEY = os.environ.get("GOOGLE_API_KEY")

@app.route("/")
def home():
    return jsonify({
        "app": "EduSmart AI",
        "status": "Backend Connected"
    })

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json(force=True, silent=True) or {}

    question = str(data.get("question", "")).strip()
    language = data.get("language", "Hindi")
    subject = data.get("subject", "General")

    if not question:
        return jsonify({"error": "Question is required"}), 400

    if not API_KEY:
        return jsonify({"error": "API key not configured"}), 500

    try:
        client = genai.Client(api_key=API_KEY)

        prompt = f"""
You are EduSmart AI, a helpful tutor for Indian
Class 11 and 12 students.

Subject: {subject}
Preferred language: {language}
Student question: {question}

Explain clearly at Class 11-12 level.
For Maths, show step-by-step solutions.
For Science, explain concepts with examples.
Use simple language and correct formulas.
Answer in the student's preferred language.
"""

        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt
        )

        reply = response.text or "Please try asking again."

        return jsonify({
            "reply": reply,
            "status": "success"
        })

    except Exception:
        app.logger.exception("Gemini API request failed")
        return jsonify({
            "error": "AI service temporarily unavailable. Please try again."
        }), 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)



from flask import Flask, request
from google import genai
import os

# Create Flask application
app = Flask(__name__)

# Check API key
if not os.environ.get("GEMINI_API_KEY"):
    raise RuntimeError("GEMINI_API_KEY is missing!")

# Connect to Gemini
client = genai.Client()


@app.route("/simplify", methods=["POST"])
def simplify():

    # Receive medical instructions
    medical_text = request.get_data(as_text=True)

    if not medical_text.strip():
        return "Please provide medical instructions.", 400

    # Instructions for AI
    prompt = f"""
    You are MedExplain, an assistant that helps people
    understand medical instructions.

    Rewrite the following instructions using clear,
    simple language.

    IMPORTANT RULES:
    1. Preserve all medication names and dosages exactly.
    2. Preserve the original frequency and timing.
    3. Never invent missing medical information.
    4. Do not recommend changing medication or treatment.
    5. Flag unclear instructions for confirmation with
       a healthcare professional.
    6. Explain medical terminology in plain language.
    7. Maintain brevity and clarity in your response.

    Organize your response into(only if applicable):

    - Simplified Explanation
    - Important Instructions
    - Safety Reminders
    - Questions to Confirm with a Healthcare Professional

    Original instructions:
    {medical_text}
    """

    try:

        # Send instructions to Gemini
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        # Return AI-generated response
        if not response.text:
            return "The AI did not generate a response.", 502

        return response.text, 200

    except Exception as e:

        print("Gemini error:", str(e))

        return "Sorry, the AI service encountered an error.", 500


if __name__ == "__main__":

    print("MedExplain AI server is running!")

    app.run(host="127.0.0.1", port=5001)

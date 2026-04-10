from flask import Flask, request, jsonify, send_from_directory
from flask import render_template

app = Flask(__name__)

def get_response(user_input):
    user_input = user_input.lower()

    # EXIT
    if user_input == "bye":
        return "Goodbye! Take care 😊"

    # GREETING
    elif any(word in user_input for word in ["hello", "hi", "hey"]):
        return "Hello! How can I assist you today?"

    # BASIC QUESTIONS
    elif "how are you" in user_input:
        return "I'm doing great 😊"

    elif "your name" in user_input:
        return "I'm CuraAI - your medical assistant 🤖"

    elif "who made you" in user_input:
        return "I was created as a medical AI assistant to help you."

    elif "what can you do" in user_input:
        return "I can help you with symptoms, basic health advice, and guidance."

    elif "unwell" in user_input:
        return "Tell me your symptoms like fever, headache, cough, etc."

    # HEALTH QUESTIONS
    elif "what is fever" in user_input:
        return "Fever is a temporary increase in body temperature, usually due to infection."

    elif "normal temperature" in user_input:
        return "Normal body temperature is around 98.6°F (37°C)."

    elif "covid" in user_input:
        return "COVID-19 symptoms include fever, cough, and fatigue. Consider testing if needed."

    elif "diet" in user_input:
        return "Eat balanced food with fruits, vegetables, and stay hydrated."

    elif "exercise" in user_input:
        return "Regular exercise keeps your body healthy and improves immunity."

    elif "sleep" in user_input:
        return "Adults should get 7-8 hours of sleep daily."

    # SYMPTOMS
    elif "fever" in user_input:
        return "Stay hydrated and take rest. Consult doctor if it persists."

    elif "cough" in user_input or "cold" in user_input:
        return "Drink warm fluids and rest."

    elif "headache" in user_input:
        return "Take rest, drink water, and avoid stress."

    elif "dizziness" in user_input:
        return "Sit down and drink water immediately."

    elif "vomiting" in user_input:
        return "Stay hydrated and avoid heavy food."

    elif "back pain" in user_input:
        return "Maintain posture and take rest."

    elif "sore throat" in user_input:
        return "Gargle with warm salt water."

    elif "allergy" in user_input:
        return "Avoid allergens and consult a doctor if severe."

    elif "infection" in user_input:
        return "Infections are caused by bacteria or viruses. Proper treatment is required."

    elif "stomach pain" in user_input:
        return "If pain is severe (7+), consult a doctor. Moderate pain: avoid spicy food. Mild pain: take rest."

    # DOCTOR SUGGESTIONS
    elif "heart" in user_input:
        return "Consult a cardiologist."

    elif "skin" in user_input:
        return "Consult a dermatologist."

    elif "teeth" in user_input or "tooth" in user_input:
        return "Visit a dentist."

    elif "eye" in user_input:
        return "Visit an ophthalmologist."

    # MEDICINE
    elif "medicine" in user_input:
        return "Please consult a doctor before taking any medicine."

    elif "paracetamol" in user_input:
        return "Paracetamol is used for fever and pain relief."

    # EMERGENCY
    elif "emergency" in user_input or "serious" in user_input:
        return "⚠️ Call emergency services immediately!"

    # GENERAL INFO
    elif "location" in user_input:
        return "We are located in City Center."

    elif "contact" in user_input or "phone" in user_input:
        return "Call us at 1234567890."

    elif "appointment" in user_input:
        return "Appointments are available for tomorrow."

    elif "tomorrow" in user_input:
        return "Please specify the timing."

    elif "timing" in user_input:
        return "We are open 24/7."

    elif "facilities" in user_input:
        return "ICU, pharmacy, lab tests available."

    # DEFAULT
    else:
        return "I didn't understand. Please describe your issue clearly."


@app.route("/")
def home():
    return send_from_directory('.', 'Workshop.html')


# 🔥 SERVE CSS + IMAGES (IMPORTANT)
@app.route("/<path:filename>")
def serve_files(filename):
    return send_from_directory('.', filename)


# CHAT API
@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_input = data.get("message")

    response = get_response(user_input)

    return jsonify({"response": response})


if __name__ == "__main__":
    print("Chatbot running at http://127.0.0.1:5000")
    app.run(debug=True)
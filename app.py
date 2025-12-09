import os
from flask import Flask, request, jsonify, render_template
from dotenv import load_dotenv

from extensions import db
from models import Patient, ChatMessage

load_dotenv()

app = Flask(__name__)

# Database config
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Initialize DB
db.init_app(app)


# Route: Home page
@app.route("/")
def home():
    return render_template("index.html")


# API route: Chat
@app.route("/chat", methods=["POST"])
def chat():

    data = request.json
    age = data.get("age")
    gender = data.get("gender")
    symptoms = data.get("symptoms")

    if not age or not gender or not symptoms:
        return jsonify({"reply": "Please provide age, gender, and symptoms."})

    # Save patient record
    patient = Patient(age=age, gender=gender, symptoms=symptoms)
    db.session.add(patient)
    db.session.commit()

    # Simple rule-based medicine suggestions
    suggestions = []
    
    if "fever" in symptoms.lower():
        suggestions.append("Paracetamol 500mg")
    if "cough" in symptoms.lower():
        suggestions.append("Dextromethorphan syrup")
    if "cold" in symptoms.lower():
        suggestions.append("Cetirizine 10mg")
    if "headache" in symptoms.lower():
        suggestions.append("Ibuprofen 200mg")

    if not suggestions:
        reply = "Sorry, I do not have information on this condition. Please consult a healthcare professional."
    else:
        reply = (
            f"Based on your symptoms, common tablets are: {', '.join(suggestions)}. "
            "This information is for educational purposes only. Consult a doctor before taking any medication."
        )

    # Save chat
    chat = ChatMessage(user_message=symptoms, bot_message=reply)
    db.session.add(chat)
    db.session.commit()

    return jsonify({"reply": reply})


# Create database tables
@app.cli.command("init-db")
def init_db():
    db.create_all()
    print("Database initialized successfully!")


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)

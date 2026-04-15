import os
import pandas as pd
import re
from flask import Flask, render_template, request
from dotenv import load_dotenv
from twilio.rest import Client

# Load environment variables
load_dotenv()

ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
FROM_NUMBER = os.getenv("TWILIO_FROM_NUMBER")

if not ACCOUNT_SID or not AUTH_TOKEN or not FROM_NUMBER:
    raise ValueError("Missing Twilio credentials in .env file")

client = Client(ACCOUNT_SID, AUTH_TOKEN)

# Validate Indian mobile numbers
def is_valid_phone(number):
    return bool(re.match(r"^[6-9]\d{9}$", str(number)))

# Send SMS
def send_sms(to_number, text):
    try:
        msg = client.messages.create(
            body=text,
            from_=FROM_NUMBER,
            to=f"+91{to_number}"
        )
        return f"Sent to {to_number} | SID: {msg.sid}"
    except Exception as e:
        return f"Failed {to_number}: {e}"

# Flask app
app = Flask(__name__)

@app.route("/")
def landing():
    return render_template("landing.html")

@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    if request.method == "POST":
        file = request.files.get("file")

        if not file:
            return "No file uploaded."

        # Read CSV
        df = pd.read_csv(file)
        results = []

        for _, row in df.iterrows():
            name = str(row.get("Name", "")).strip()
            phone = str(row.get("Mobile Number", "")).strip()
            message = str(row.get("Message", "")).strip()

            if not name or not message or not is_valid_phone(phone):
                results.append(f"Skipped {phone}")
                continue

            final_msg = f"Hi {name}, {message}"
            result = send_sms(phone, final_msg)
            results.append(result)

        return "<br>".join(results)

    # GET → show upload form
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, request
import requests
import os

app = Flask(_name_)

PAGE_ACCESS_TOKEN = os.getenv("PAGE_ACCESS_TOKEN")
VERIFY_TOKEN = os.getenv("VERIFY_TOKEN")

@app.route("/")
def home():
    return "Bot Quang Anh 2 đang chạy"

@app.route("/webhook", methods=["GET"])
def verify():
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")
    if token == VERIFY_TOKEN:
        return challenge
    return "Sai token"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    if "entry" in data:
        for entry in data["entry"]:
            for messaging in entry["messaging"]:
                if "message" in messaging:
                    sender_id = messaging["sender"]["id"]
                    message_text = messaging["message"].get("text")
                    if message_text:
                        send_message(sender_id, "Chào bạn 👋 Thuốc lào Quảng Định đây!")
    return "OK"

def send_message(psid, text):
    url = f"https://graph.facebook.com/v18.0/me/messages?access_token={PAGE_ACCESS_TOKEN}"
    payload = {
        "recipient": {"id": psid},
        "message": {"text": text}
    }
    requests.post(url, json=payload)

if _name_ == "_main_":
    app.run(host="0.0.0.0", port=10000)
graph.facebook.com

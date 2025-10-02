from flask import Flask, request, jsonify, send_file
import requests
import json

app = Flask(__name__)

# Simulated data
data = {
    "whatsapp_messages": "Message 1, Message 2, Message 3...",
    "photos": "Photo 1, Photo 2, Photo 3...",
    "instagram": "Instagram posts and media...",
    "tinder": "Tinder matches and activity...",
    "sms": "SMS 1, SMS 2, SMS 3...",
    "location": "Current GPS coordinates..."
}

@app.route('/')
def home():
    return send_file('index.html')

@app.route('/get_messages', methods=['GET'])
def get_messages():
    return jsonify({"data": data["whatsapp_messages"]})

@app.route('/get_photos', methods=['GET'])
def get_photos():
    return jsonify({"data": data["photos"]})

@app.route('/get_instagram', methods=['GET'])
def get_instagram():
    return jsonify({"data": data["instagram"]})

@app.route('/get_tinder', methods=['GET'])
def get_tinder():
    return jsonify({"data": data["tinder"]})

@app.route('/get_sms', methods=['GET'])
def get_sms():
    return jsonify({"data": data["sms"]})

@app.route('/get_location', methods=['GET'])
def get_location():
    return jsonify({"data": data["location"]})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

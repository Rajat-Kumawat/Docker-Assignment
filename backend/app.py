from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient

app = Flask(__name__)
CORS(app)  # Allows the Node.js frontend to make requests

# Use 'mongodb' as the hostname because that will be the service name in Docker Compose
client = MongoClient("mongodb://mongodb:27017/")
db = client.todo_db

@app.route('/submittodoitem', methods=['POST'])
def submit_todo():
    data = request.json
    item = {
        "itemName": data.get('itemName'),
        "itemDescription": data.get('itemDescription'),
        "itemId": data.get('itemId'),
        "itemUUID": data.get('itemUUID'),
        "itemHash": data.get('itemHash')
    }
    db.items.insert_one(item)
    return jsonify({"status": "success", "message": "Data saved to MongoDB!"}), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
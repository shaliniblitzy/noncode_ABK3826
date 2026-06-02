from flask import Flask, jsonify, request
from typing import Optional
import csv
import xml.etree.ElementTree as ET

app = Flask(__name__)

def load_users() -> list[dict]:
    users = []
    with open('data/users.csv', newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            users.append(row)
    return users

def load_config() -> dict:
    tree = ET.parse('config/app-config.xml')
    root = tree.getroot()
    return {'name': root.find('application/name').text,
            'version': root.find('application/version').text}

@app.route('/api/users')
def get_users():
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 20))
    users = load_users()
    start = (page - 1) * per_page
    return jsonify({'users': users[start:start + per_page],
                    'total': len(users), 'page': page})

@app.route('/api/users/<int:user_id>')
def get_user(user_id: int):
    users = load_users()
    user = next((u for u in users if int(u['id']) == user_id), None)
    if not user:
        return jsonify({'error': 'Not found'}), 404
    return jsonify(user)

@app.route('/api/config')
def get_config():
    return jsonify(load_config())

if __name__ == '__main__':
    app.run(debug=True, port=5000)

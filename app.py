from flask import Flask, request ,jsonify
from database import init_db
import sqlite3

app = Flask(__name__)

init_db()

@app.route('/')
def home():
    return {"message": "chat API is running!"}

def get_db():
    return sqlite3.connect('chat.db')

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    conn = get_db()
    cursor = conn.cursor()
    try:
        cursor.execute(""
        "INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
    except:
        return jsonify({"error": "Username already exists"})
    
    finally:
        conn.close()
    return jsonify({"message": "User registered successfully"})

if __name__ == '__main__':
    app.run(debug=True)


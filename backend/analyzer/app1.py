from flask import Flask, request, jsonify, send_from_directory
import os
import sqlite3

app = Flask(__name__)

# --- Database Setup ---
DB_PATH = os.path.join(os.path.dirname(__file__), "users.db")

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# --- Frontend Folder ---
FRONTEND_FOLDER = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../frontend'))

print("Current file directory:", os.path.dirname(__file__))
print("Frontend folder path:", FRONTEND_FOLDER)
print("Exists:", os.path.exists(FRONTEND_FOLDER))

if not os.path.exists(FRONTEND_FOLDER):
    raise FileNotFoundError(f"Frontend folder not found at {FRONTEND_FOLDER}")

# --- Serve Frontend ---
@app.route("/")
def serve_index():
    return send_from_directory(FRONTEND_FOLDER, "index.html")

@app.route("/<path:path>")
def serve_static(path):
    return send_from_directory(FRONTEND_FOLDER, path)

# --- Registration Route ---
@app.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")
    
    if not username or not password:
        return jsonify({"success": False, "message": "Username and password required"}), 400
    
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        conn.close()
        return jsonify({"success": True, "message": "Registration successful"})
    except sqlite3.IntegrityError:
        return jsonify({"success": False, "message": "Username already exists"}), 400

# --- Login Route ---
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"success": False, "message": "Username and password required"}), 400
    
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    user = c.fetchone()
    conn.close()
    
    if user:
        return jsonify({"success": True, "message": "Login successful"})
    else:
        return jsonify({"success": False, "message": "Invalid credentials"}), 401

# --- Placeholder: ATS Analysis Routes ---
@app.route("/analyze", methods=["POST"])
def analyze_resume():
    # TODO: implement resume and JD analysis
    return jsonify({"success": True, "message": "Analysis done", "score": 85})

# --- Run App ---
if __name__ == "__main__":
    app.run(debug=True)

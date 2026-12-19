from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return "<h1>CI/CD Lab 7</h1><p>Flask app is running</p>"

@app.route("/submit", methods=["POST"])
def submit():
    data = request.get_json(silent=True) or {}
    name = data.get("name", "").strip()
    if not name:
        return jsonify({"error": "name is required"}), 400
    return jsonify({"message": f"Hello, {name}!"}), 200

if __name__ == "__main__":
    app.run(debug=True, port=5000)
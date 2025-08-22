from flask import Flask, jsonify
app = Flask(__name__)

@app.route("/")
def home():
    return "Hello, DevOps World! 🎉"

@app.route("/health")
def health():
    return jsonify(status="ok"), 200

if __name__ == "__main__":
    # Use 7001 to avoid macOS conflicts on 5000
    app.run(host="0.0.0.0", port=7001)

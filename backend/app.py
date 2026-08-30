from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    my_name = "deepesh"
    return f"Backend API is running! Created by {my_name}"

@app.route("/health")
def health():
    return jsonify({
    "status": "UP"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
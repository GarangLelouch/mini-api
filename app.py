from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify(message="API Python en ligne 😎")

@app.route("/status")
def status():
    return jsonify(status="OK", author="garang")
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
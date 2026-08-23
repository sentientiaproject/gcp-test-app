import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def hello_world():
    return """
    <html>
        <head><title>GCP Test App</title></head>
        <body style="font-family: Arial, sans-serif; text-align: center; padding-top: 50px;">
            <h1 style="color: #4285F4;">🚀 Hello from Google Cloud Run!</h1>
            <p>Your test app is running successfully.</p>
        </body>
    </html>
    """

@app.route("/api/health")
def health_check():
    return jsonify(status="ok", message="Service healthy")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)

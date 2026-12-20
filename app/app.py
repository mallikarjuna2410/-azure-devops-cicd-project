from flask import Flask, jsonify
from datetime import datetime, timezone

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "message": "Azure DevOps CI/CD Pipeline Project",
        "status": "Application Running Successfully",
        "technology": "Python Flask",
        "version": "1.0.0"
    }), 200


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }), 200


@app.route("/info")
def info():
    return jsonify({
        "project": "End-to-End CI/CD Pipeline",
        "platform": "Microsoft Azure",
        "deployment_targets": [
            "Azure App Service",
            "Azure Virtual Machine",
            "Azure Kubernetes Service"
        ]
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
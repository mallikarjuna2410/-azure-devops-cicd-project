from flask import Flask, jsonify
from datetime import datetime, timezone

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "message": "End-to-End CI/CD Pipeline Project",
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
        "platform": "GitHub Actions",
        "container_registry": "GitHub Container Registry",
        "deployment_platform": "Docker Desktop Kubernetes",
        "deployment_targets": [
            "Docker Containers",
            "Kubernetes Deployment",
            "Kubernetes NodePort Service",
            "Kubernetes Horizontal Pod Autoscaler"
        ]
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
# End-to-End CI/CD Pipeline with GitHub Actions, Docker and Kubernetes

## Project Overview

This project demonstrates an end-to-end DevOps CI/CD pipeline that automates application testing, Docker image building, container registry publishing, Kubernetes deployment, and horizontal pod autoscaling.

The application is developed using Python Flask and deployed locally on Kubernetes using Docker Desktop.

GitHub Actions automates the CI/CD workflow, while GitHub Container Registry (GHCR) stores the Docker image.

## Architecture

Developer
    |
    v
GitHub Repository
    |
    v
GitHub Actions
    |
    v
Install Dependencies
    |
    v
Pytest Testing
    |
    v
Docker Image Build
    |
    v
GitHub Container Registry (GHCR)
    |
    v
Docker Desktop Kubernetes
    |
    v
Kubernetes Deployment (2 Replicas)
    |
    v
Kubernetes Service
    |
    v
Flask Application
    |
    v
Metrics Server
    |
    v
Horizontal Pod Autoscaler (HPA)
    |
    v
Automatic Scaling (2 to 4 Pods)


## Technology Stack

- Python 3.10
- Flask
- Pytest
- Docker
- GitHub Actions
- GitHub Container Registry (GHCR)
- Kubernetes
- Docker Desktop
- Metrics Server
- Horizontal Pod Autoscaler (HPA)
- Git and GitHub


## Application Endpoints

| Endpoint | Description |
|---|---|
| / | Displays application information |
| /health | Checks application health |
| /info | Displays project information and deployment targets |

The application runs on port 5000.

## CI/CD Pipeline

The GitHub Actions workflow performs these steps:

1. Checks out the source code.
2. Sets up Python 3.10.
3. Installs application dependencies.
4. Runs automated tests using Pytest.
5. Builds the Docker image.
6. Authenticates with GitHub Container Registry.
7. Tags and publishes the Docker image to GHCR.

## Docker Image

ghcr.io/mallikarjuna2410/azure-devops-flask:latest


## Kubernetes Deployment

The Flask application is deployed on a local Kubernetes cluster using Docker Desktop.

### Deployment Configuration

- Deployment Name: azure-devops-flask
- Container Image: GHCR
- Number of Replicas: 2
- Container Port: 5000
- Service Type: NodePort
- NodePort: 30500
- Health Monitoring: Readiness and Liveness Probes
- Resource Requests and Limits: Configured

### Horizontal Pod Autoscaling

The project uses Kubernetes Horizontal Pod Autoscaler (HPA).

| Configuration | Value |
|---|---|
| Minimum Replicas | 2 |
| Maximum Replicas | 4 |
| CPU Target Utilization | 70% |
| Scale Down Stabilization | 60 seconds |

### Autoscaling Verification

Successfully tested automatic scaling:

- Initial replicas: 2
- Under CPU load: Scaled to 4 replicas
- After CPU load stopped: Scaled back to 2 replicas

The Metrics Server provides CPU usage information to the HPA.


## Installation and Deployment

### 1. Clone the Repository

git clone https://github.com/mallikarjuna2410/-azure-devops-cicd-project.git
cd -azure-devops-cicd-project

### 2. Install Python Dependencies

pip install -r app/requirements.txt

### 3. Run Unit Tests

python -m pytest tests/ -v

### 4. Build Docker Image

docker build -t azure-devops-flask:latest .

### 5. Deploy to Kubernetes

kubectl apply -f kubernetes/deployment.yaml
kubectl apply -f kubernetes/service.yaml
kubectl apply -f kubernetes/hpa.yaml

### 6. Verify Deployment

kubectl get pods
kubectl get services
kubectl get hpa
kubectl top pods

### 7. Access Application

kubectl port-forward service/azure-devops-flask-service 5002:5000

Open http://localhost:5002 in your browser.

## Project Structure

    app/              Flask application
    tests/            Pytest test cases
    kubernetes/       Deployment, Service and HPA manifests
    .github/workflows GitHub Actions pipeline
    Dockerfile        Docker image configuration
    README.md         Project documentation

## Key Learning Outcomes

- CI/CD pipeline automation
- Automated Python testing
- Docker image creation and publishing
- GitHub Actions workflow configuration
- Kubernetes application deployment
- Kubernetes service exposure
- Metrics Server configuration
- Horizontal pod autoscaling
- Monitoring CPU utilization and pod scaling

## Important Note

This project uses GitHub Actions, GitHub Container Registry, Docker Desktop and local Kubernetes as free alternatives to paid cloud infrastructure.

It is inspired by Azure DevOps deployment concepts, but it does not claim deployment to actual Azure cloud services.


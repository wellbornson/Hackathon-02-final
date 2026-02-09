# Deployment Quickstart: CLICK on K8s

## Prerequisites
- Docker Desktop (with Gordon enabled)
- Minikube
- Helm
- kubectl / kubectl-ai
- kagent

## 1. Start Environment
```bash
minikube start --driver=docker
eval $(minikube docker-env) # Point shell to Minikube's Docker daemon
```

## 2. Build Images (via Gordon)
*Use the Docker AI Agent for this step.*
```bash
docker ai "Build the frontend image from ./frontend as click-frontend:v1 using multi-stage build"
docker ai "Build the backend image from ./backend as click-backend:v1"
```

## 3. Generate & Deploy Helm Chart
*Use kubectl-ai to generate the chart.*
```bash
kubectl-ai "Generate a helm chart 'click-chart' for a React frontend (port 3000) and Node/Python backend (port 5000), 2 replicas each, NodePort for frontend"
```

*Review generated files, then install:*
```bash
helm install click-release ./click-chart
```

## 4. Verify & Optimize
```bash
kagent "analyze the cluster health"
kubectl-ai "scale the backend to 3 replicas"
minikube service click-release-frontend --url
```

# Quickstart: Phase V Part B

## Prerequisites
- Minikube started
- Dapr initialized on cluster (`dapr init -k`)
- Helm installed

## Setup Infrastructure
1. **Install Redpanda**:
   ```bash
   helm repo add redpanda https://charts.redpanda.com
   helm install redpanda redpanda/redpanda --namespace redpanda --create-namespace
   ```
2. **Apply Dapr Components**:
   ```bash
   kubectl apply -f infrastructure/dapr/pubsub.yaml
   kubectl apply -f infrastructure/dapr/statestore.yaml
   ```

## Deploy Services
1. **Build Images**:
   ```bash
   eval $(minikube docker-env)
   docker build -t todo-service:latest ./services/todo-service
   docker build -t notification-service:latest ./services/notification-service
   docker build -t recurring-service:latest ./services/recurring-service
   ```
2. **Apply K8s Manifests**:
   ```bash
   kubectl apply -f infrastructure/k8s/
   ```

## Verification
1. Create a task via UI/API.
2. Check `notification-service` logs:
   ```bash
   kubectl logs -l app=notification-service -c notification-service
   ```
   Expect to see: `[INFO] Received TaskCreated event for ID: X`

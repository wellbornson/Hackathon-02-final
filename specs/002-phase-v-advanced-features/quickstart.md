# Quickstart: Phase V Deployment

## Local Development (Minikube)

### 1. Prerequisites
- Minikube installed.
- Dapr CLI installed.
- Helm installed.

### 2. Start Cluster & Dapr
```bash
minikube start
dapr init -k
```

### 3. Deploy Infrastructure (Kafka/PostgreSQL)
```bash
# Add Redpanda Helm Repo
helm repo add redpanda https://charts.redpanda.com/
helm install redpanda redpanda/redpanda --set storage.persistentVolume.enabled=false

# Apply Dapr Components
kubectl apply -f infrastructure/dapr/pubsub.yaml
kubectl apply -f infrastructure/dapr/statestore.yaml
```

### 4. Build & Deploy Services
```bash
# Set docker env to minikube
eval $(minikube docker-env)

# Build images
docker build -t todo-service:latest ./services/todo-service
docker build -t notification-service:latest ./services/notification-service

# Deploy via Helm or YAML
kubectl apply -f infrastructure/k8s/
```

### 5. Access Frontend
```bash
minikube service frontend
```

## Troubleshooting
- **Check Dapr Logs:** `dapr logs -a todo-service -k`
- **Check Kafka Topics:** `kubectl exec -it redpanda-0 -- rpk topic list`
- **Check State:** Connect to Neon DB and query `dapr_state` table.

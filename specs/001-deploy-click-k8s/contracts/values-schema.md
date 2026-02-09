# Helm Values Contract (click-chart)

```yaml
global:
  environment: local

frontend:
  image:
    repository: click-frontend
    tag: v1
    pullPolicy: Never # Local Minikube image
  replicaCount: 2
  service:
    type: NodePort
    port: 3000
    nodePort: 30000 # Optional fixed port
  resources:
    limits:
      cpu: 500m
      memory: 512Mi
    requests:
      cpu: 200m
      memory: 256Mi

backend:
  image:
    repository: click-backend
    tag: v1
    pullPolicy: Never
  replicaCount: 2
  service:
    type: ClusterIP
    port: 5000
  env:
    # Environment variables to pass to the container
    port: 5000
  resources:
    limits:
      cpu: 500m
      memory: 512Mi
    requests:
      cpu: 200m
      memory: 256Mi
```

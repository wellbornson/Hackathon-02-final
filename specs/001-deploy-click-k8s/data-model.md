# Infrastructure Data Model: CLICK on K8s

## Artifacts

### Docker Images
| Image Name | Tag | Source Path | Base Image (Expected) | Exposed Port |
|------------|-----|-------------|-----------------------|--------------|
| `click-frontend` | `v1` | `./frontend` | `node:18-alpine` / `nginx:alpine` | 3000 |
| `click-backend` | `v1` | `./backend` | `python:3.11-slim` / `node:18` | 5000 |

### Helm Chart (`click-chart`)
| Resource | Name | Description | Replicas |
|----------|------|-------------|----------|
| Deployment | `frontend` | React App container | 2 |
| Deployment | `backend` | API Server container | 2 |
| Service | `frontend-svc` | Exposes frontend (NodePort) | N/A |
| Service | `backend-svc` | Exposes backend (ClusterIP) | N/A |
| ConfigMap | `click-config` | Env vars (API URLs) | N/A |

### Environment Variables
- **Frontend**: `REACT_APP_API_URL` -> `http://backend-svc:5000`
- **Backend**: `DB_CONNECTION_STRING` (if applicable)

## Relationships
- **Frontend Pods** -> connect to -> **Backend Service** (Internal DNS)
- **User Browser** -> connects to -> **Frontend Service** (NodePort IP)

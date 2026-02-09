# Stage 1: Build Frontend
FROM node:20-alpine AS frontend-builder
WORKDIR /app/frontend
COPY frontend/package*.json ./
RUN npm ci
COPY frontend/ .
ARG NEXT_PUBLIC_API_URL=""
ENV NEXT_PUBLIC_API_URL=${NEXT_PUBLIC_API_URL}
RUN npm run build

# Stage 2: Build Backend
FROM python:3.11-slim AS backend-builder
WORKDIR /app/backend
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY backend/ .

# Stage 3: Final Image
FROM node:20-alpine AS runner
WORKDIR /app

# Install Python and Nginx
RUN apk add --no-cache python3 py3-pip nginx supervisor && \
    mkdir -p /var/log/supervisor && \
    touch /var/log/backend.err.log /var/log/backend.out.log /var/log/frontend.err.log /var/log/frontend.out.log /var/log/nginx.err.log /var/log/nginx.out.log && \
    chmod -R 777 /var/log

# Copy frontend standalone build
COPY --from=frontend-builder /app/frontend/.next/standalone ./frontend
COPY --from=frontend-builder /app/frontend/.next/static ./frontend/.next/static
COPY --from=frontend-builder /app/frontend/public ./frontend/public

# Copy backend
COPY --from=backend-builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --from=backend-builder /usr/local/bin /usr/local/bin
COPY --from=backend-builder /app/backend ./backend

# Nginx config
COPY nginx.conf /etc/nginx/http.d/default.conf

# Supervisor config
COPY supervisord.conf /etc/supervisord.conf

# Environment variables for backend
ENV DATABASE_URL="postgresql://neondb_owner:npg_6vPFk1Gjbqtu@ep-snowy-math-a43xz85w-pooler.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"
ENV BETTER_AUTH_SECRET="f4d8e9a2b3c1d0e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9"
ENV PORT=5000
ENV NEXT_PUBLIC_API_URL=""

EXPOSE 7860

CMD ["/usr/bin/supervisord", "-c", "/etc/supervisord.conf"]

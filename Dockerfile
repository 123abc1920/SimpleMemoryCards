FROM node:20-alpine AS frontend-builder
WORKDIR /app/frontend/cards
COPY frontend/cards/package*.json ./
RUN npm ci
COPY frontend/cards/ ./
RUN npm run build

FROM python:3.11-slim
WORKDIR /app

COPY backend/requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/ .
COPY --from=frontend-builder /app/frontend/cards/dist ./dist

CMD sh -c "alembic upgrade head && uvicorn main:init_app --factory --host 0.0.0.0 --port ${APP_PORT}"

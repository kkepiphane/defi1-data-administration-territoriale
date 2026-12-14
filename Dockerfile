# Image de mise en ligne du tableau de bord (gunicorn, port 8050).
#   docker build -t securite-routiere-togo .
#   docker run -p 8050:8050 securite-routiere-togo
FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8050
# --preload : les données sont préparées une seule fois puis partagées par les processus
CMD ["gunicorn", "wsgi:server", "--bind", "0.0.0.0:8050", "--workers", "2", "--timeout", "120", "--preload"]

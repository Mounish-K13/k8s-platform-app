FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY *.py collect_loop.sh ./
COPY templates/ ./templates/
COPY deployments/ ./deployments/
RUN mkdir -p data logs uploads && chmod +x collect_loop.sh

EXPOSE 5000

CMD ["sh", "-c", "./collect_loop.sh & exec python3 -c 'from dashboard_api import app; app.run(host=\"0.0.0.0\", port=5000, debug=False)'"]

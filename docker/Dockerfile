FROM python:3.10-slim

WORKDIR /app

RUN apt-get update && apt-get install -y cron && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Copia arquivo de cron
COPY crontab /etc/cron.d/worker-cron

# Permissão correta
RUN chmod 0644 /etc/cron.d/worker-cron

# Registra cron
RUN crontab /etc/cron.d/worker-cron

# Cria log file
RUN touch /var/log/cron.log

CMD ["cron", "-f"]
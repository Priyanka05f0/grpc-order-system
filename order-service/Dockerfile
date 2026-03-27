FROM python:3.11

WORKDIR /app

COPY . .

RUN pip install grpcio grpcio-tools grpcio-health-checking

CMD ["python", "server.py"]
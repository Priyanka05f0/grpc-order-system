# gRPC Order Management System

This project implements a microservices-based order processing system using gRPC and Docker.

## Services

- Order Service (Port: 50051)
- Inventory Service (Port: 50052)
- Notification Service (Port: 50053)

## Features

- gRPC communication using Protocol Buffers
- Unary RPC (CreateOrder)
- Server Streaming RPC (SubscribeStockUpdates)
- Bidirectional Streaming RPC (SubscribeNotifications)
- Error handling using gRPC status codes
- Health checking for all services
- Dockerized microservices

## Setup Instructions

1. Clone the repository
2. Run the services:

```bash
docker-compose up --build
```
 3. Run client:
 ```bash
python client.py
```
### Example

Enter product: phone
Enter quantity: 2
Output: Order Confirmed


### Technologies

- Python
- gRPC
- Protocol Buffers
- Docker

---
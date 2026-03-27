import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import grpc
from concurrent import futures
import uuid

import order_pb2
import order_pb2_grpc

from grpc_health.v1 import health, health_pb2, health_pb2_grpc


# Connect to Inventory Service
def check_inventory(product, quantity):
    channel = grpc.insecure_channel('inventory-service:50052')
    stub = order_pb2_grpc.InventoryServiceStub(channel)

    request = order_pb2.InventoryRequest(
        product_id=product,
        quantity=quantity
    )

    response = stub.CheckInventory(request)
    return response.available


class OrderService(order_pb2_grpc.OrderServiceServicer):

    def CreateOrder(self, request, context):
        product = request.product_id
        quantity = request.quantity

        print(f"Received Order: {product}, Quantity: {quantity}")

        available = check_inventory(product, quantity)

        # ✅ gRPC Error Handling
        if not available:
            context.abort(grpc.StatusCode.FAILED_PRECONDITION, "Item out of stock")

        order_id = str(uuid.uuid4())

        return order_pb2.CreateOrderResponse(
            order_id=order_id,
            status="CONFIRMED"
        )


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    order_pb2_grpc.add_OrderServiceServicer_to_server(OrderService(), server)

    # Health Check
    health_servicer = health.HealthServicer()
    health_pb2_grpc.add_HealthServicer_to_server(health_servicer, server)
    health_servicer.set('', health_pb2.HealthCheckResponse.SERVING)

    server.add_insecure_port('[::]:50051')
    server.start()

    print("Order Service running on port 50051...")
    server.wait_for_termination()


if __name__ == '__main__':
    serve()
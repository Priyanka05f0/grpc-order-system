import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import grpc
from concurrent import futures
import time

import order_pb2
import order_pb2_grpc

from grpc_health.v1 import health, health_pb2, health_pb2_grpc

# Dummy inventory
inventory = {
    "laptop": 10,
    "phone": 5,
    "tablet": 2
}

class InventoryService(order_pb2_grpc.InventoryServiceServicer):

    def CheckInventory(self, request, context):
        product = request.product_id
        quantity = request.quantity

        if product in inventory and inventory[product] >= quantity:
            return order_pb2.InventoryResponse(available=True)
        else:
            return order_pb2.InventoryResponse(available=False)

    # ✅ Server Streaming
    def SubscribeStockUpdates(self, request, context):
        product = request.product_id

        for i in range(3):
            yield order_pb2.StockUpdate(
                product_id=product,
                stock_level=inventory.get(product, 0) - i
            )
            time.sleep(1)


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    order_pb2_grpc.add_InventoryServiceServicer_to_server(InventoryService(), server)

    # Health Check
    health_servicer = health.HealthServicer()
    health_pb2_grpc.add_HealthServicer_to_server(health_servicer, server)
    health_servicer.set('', health_pb2.HealthCheckResponse.SERVING)

    server.add_insecure_port('[::]:50052')
    server.start()

    print("Inventory Service running on port 50052...")
    server.wait_for_termination()


if __name__ == '__main__':
    serve()
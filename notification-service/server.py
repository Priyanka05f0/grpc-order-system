import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import grpc
from concurrent import futures

import order_pb2
import order_pb2_grpc

from grpc_health.v1 import health, health_pb2, health_pb2_grpc


class NotificationService(order_pb2_grpc.NotificationServiceServicer):

    # ✅ Bidirectional Streaming
    def SubscribeNotifications(self, request_iterator, context):
        for req in request_iterator:
            print(f"Notification received: {req.order_id} - {req.status}")

            yield order_pb2.NotificationAck(
                order_id=req.order_id,
                ack_status="RECEIVED"
            )


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    order_pb2_grpc.add_NotificationServiceServicer_to_server(NotificationService(), server)

    # ✅ Health Check
    health_servicer = health.HealthServicer()
    health_pb2_grpc.add_HealthServicer_to_server(health_servicer, server)
    health_servicer.set('', health_pb2.HealthCheckResponse.SERVING)

    server.add_insecure_port('[::]:50053')
    server.start()

    print("Notification Service running on port 50053...")
    server.wait_for_termination()


if __name__ == '__main__':
    serve()
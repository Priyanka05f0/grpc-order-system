import grpc
import order_pb2
import order_pb2_grpc


def run():
    channel = grpc.insecure_channel('localhost:50051')
    stub = order_pb2_grpc.OrderServiceStub(channel)

    product = input("Enter product name (laptop/phone/tablet): ")
    quantity = int(input("Enter quantity: "))

    request = order_pb2.CreateOrderRequest(
        product_id=product,
        quantity=quantity
    )

    try:
        response = stub.CreateOrder(request)

        print("Order ID:", response.order_id)
        print("Status:", response.status)

    except grpc.RpcError as e:
        print("Error:", e.details())


if __name__ == '__main__':
    run()
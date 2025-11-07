from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Product
from .serializers import ProductSerializer

class FirstAPIView(APIView):
    def get(self, request):
        print(request.GET)
        data = {
            "message": "Hello, this is my first API view!"
        }
        return Response(data, status=status.HTTP_200_OK)
    
    def post(self, request):
        body = request.data
        if body:
            data = {
                "message": "Data received successfully!"
            }
            return Response(data, status=status.HTTP_201_CREATED)
        data = {
                "message": "No data provided."
            }
        return Response(data, status=status.HTTP_404_NOT_FOUND)
    
class GetProductsAPIView(APIView):
    def get(self, request):
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        data = {
            "message": "Products retrieved successfully!",
            "status": True,
            "products": serializer.data
        }
        return Response(data, status=status.HTTP_200_OK)
    
class CreateProductAPIView(APIView):
    def post(self, request):
        data = request.data
        serializer = ProductSerializer(data=data)
        serializer.is_valid(raise_exception=True)

        name = serializer.validated_data.get('name')
        price = serializer.validated_data.get('price')
        description = serializer.validated_data.get('description')
        product = Product.objects.create(
            name=name,
            price=price,
            description=description
        )
        data = {
            "message": "Product created successfully!",
            "status": True,
            "product": ProductSerializer(product).data
        }
        return Response(serializer.data)
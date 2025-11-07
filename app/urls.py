from django.urls import path
from .views import FirstAPIView, GetProductsAPIView, CreateProductAPIView

urlpatterns = [
    path('hello/', FirstAPIView.as_view()),
    path('products/', GetProductsAPIView.as_view()),
    path('products/create/', CreateProductAPIView.as_view()),
]
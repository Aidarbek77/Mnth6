# products/views.py
from rest_framework import viewsets, permissions
from products.models import Product
from users.serializers import ProductSerializer
from users.permissions import IsModerator

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = (IsModerator,)

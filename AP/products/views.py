from rest_framework import viewsets, permissions
from .models import Product
from .serializers import ProductSerializer
from accounts.permissions import IsModerator

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get_permissions(self):
        if self.request.user.is_staff:
            return [IsModerator()]
        return [permissions.IsAuthenticated()]

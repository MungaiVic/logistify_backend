from rest_framework.viewsets import ModelViewSet

from orders import models
from orders.serializers import OrderSerializer


# Create your views here.
class OrdersViewSet(ModelViewSet):
    serializer_class = OrderSerializer

    def get_queryset(self):
        if self.request.headers.get("org_id"):
            org_id = self.request.headers.get("org_id")
            return models.Order.objects.filter(handler__order=org_id)
        return super().get_serializer_class()

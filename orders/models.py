import uuid

from django.db import models

from .constants import ORDER_STATUS


class Order(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )
    name = models.CharField(max_length=255, null=False, blank=False)
    description = models.CharField(max_length=500, null=False, blank=False)
    origin = models.CharField(max_length=400, null=False, blank=False)
    destination = models.CharField(max_length=400, null=False,
                                   blank=False, help_text="Where the goods are going")
    tracking_id = models.CharField(max_length=12)
    order_initiator = models.CharField(max_length=50, help_text="Entity that made the order")
    handler = models.ForeignKey('authapp.Organization', null=True,
                                blank=True, on_delete=models.PROTECT)
    status = models.CharField(choices=ORDER_STATUS, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

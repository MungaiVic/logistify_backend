import uuid

from django.contrib.auth.models import AbstractUser, Group, Permission
from django.db import models


class TimestampObject(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class CustomUser(AbstractUser):
    ORGANIZATION_ROLES = (
        ('admin', 'Admin'),
        ('super_admin', 'Super Admin'),
        ('office_admin', 'Office Admin'),
    )

    organization = models.ForeignKey(
        'Organization',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="users"
    )
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )
    role = models.CharField(max_length=20, choices=ORGANIZATION_ROLES)
    phone = models.CharField(max_length=50, null=True, blank=True)
    # Override groups and user_permissions to avoid clashes
    groups = models.ManyToManyField(
        Group,
        related_name="custom_user_groups",
        blank=True
    )
    user_permissions = models.ManyToManyField(
        Permission,
        related_name="custom_user_permissions",
        blank=True
    )

    def __str__(self):
        return f"{self.username} ({self.role})"


class Organization(TimestampObject):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
                          )
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

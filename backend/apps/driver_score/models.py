from django.conf import settings
from django.db import models


class Complaint(models.Model):
    class ComplaintType(models.TextChoices):
        SERVICE = "SERVICE", "服务态度"
        DRIVING = "DRIVING", "驾驶行为"
        HYGIENE = "HYGIENE", "车内卫生"
        DETOUR = "DETOUR", "绕路"
        OTHER = "OTHER", "其他"

    driver = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="complaints")
    order = models.ForeignKey("orders.TripOrder", on_delete=models.SET_NULL, null=True, blank=True)
    type = models.CharField(max_length=20, choices=ComplaintType.choices, default=ComplaintType.OTHER)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

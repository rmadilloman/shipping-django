from django.db import models
from django.utils import timezone


class Usuario(models.Model):
    name = models.CharField(max_length=50)
    email = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=128)
    createdAt = models.DateTimeField(default=timezone.now)
    updatedAt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Guia(models.Model):
    trackingNumber = models.CharField(max_length=15, unique=True)
    origin = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    createdAt = models.DateTimeField(default=timezone.now)
    updatedAt = models.DateTimeField(auto_now=True)
    currentStatus = models.CharField(max_length=20, default="Pendiente")

    def __str__(self):
        return self.trackingNumber


class Estatus(models.Model):
    guide = models.ForeignKey(Guia, on_delete=models.CASCADE, related_name="historial")
    status = models.CharField(max_length=20)
    timestamp = models.DateTimeField(default=timezone.now)
    updatedBy = models.CharField(max_length=50)
    class Meta:
        verbose_name_plural = "Estatus"

    def __str__(self):
        return f"{self.guide.trackingNumber} - {self.status}"
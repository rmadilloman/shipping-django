from rest_framework import serializers
from .models import Guia, Estatus, Usuario


class EstatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Estatus
        fields = '__all__'


class GuiaSerializer(serializers.ModelSerializer):
    historial = EstatusSerializer(many=True, read_only=True)

    class Meta:
        model = Guia
        fields = '__all__'


class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = '__all__'
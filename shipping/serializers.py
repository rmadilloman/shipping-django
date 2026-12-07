from rest_framework import serializers
from django.contrib.auth.hashers import make_password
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
        fields = ['id', 'name', 'email', 'password', 'createdAt', 'updatedAt']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def create(self, validated_data):
        validated_data['password'] = make_password(validated_data.get('password'))
        return super().create(validated_data)

    def update(self, instance, validated_data):
        # only hash the password if it is being updated
        password = validated_data.get('password', None)
        if password:
            validated_data['password'] = make_password(password)
        return super().update(instance, validated_data)
from django.db import transaction
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Guia, Estatus, Usuario
from .serializers import GuiaSerializer, EstatusSerializer, UsuarioSerializer

class GuiaViewSet(viewsets.ModelViewSet):
    queryset = Guia.objects.all().prefetch_related('historial')
    serializer_class = GuiaSerializer

    def perform_create(self, serializer):

        guide = serializer.save()

        # initial state
        Estatus.objects.create(
            guide=guide,
            status=guide.currentStatus,
            updatedBy="user"
        )

    @transaction.atomic
    def partial_update(self, request, *args, **kwargs):
        instance = self.get_object()
        old_status = instance.currentStatus

        serializer = self.get_serializer(
            instance,
            data=request.data,
            partial=True
        )
        serializer.is_valid(raise_exception=True)
        updated_guide = serializer.save()

        if updated_guide.currentStatus != old_status:
            Estatus.objects.create(
                guide=updated_guide,
                status=updated_guide.currentStatus,
                updatedBy="user"
            )

        # return its updated history
        response_serializer = self.get_serializer(updated_guide)
        return Response(response_serializer.data)



class EstatusViewSet(viewsets.ModelViewSet):
    queryset = Estatus.objects.all()
    serializer_class = EstatusSerializer


class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer
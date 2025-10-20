
from django.shortcuts import render
from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import action
from django_filters.rest_framework import DjangoFilterBackend
from .models import room
from .serializers import roomserializer
# Create your views here.


class RoomViewSet(viewsets.ModelViewSet):
    queryset = room.objects.all()
    serializer_class = roomserializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["hotel", "RoomType", "IsAvailable"]

    
    def get_permissions(self):
        user = self.request.user
        if self.action in ["create", "update", "partial_update", "destroy", "toggle_availability"]:
            return [permissions.IsAdminUser()]  
        return [permissions.AllowAny()] 

    
    @action(detail=True, methods=["post"], permission_classes=[permissions.IsAdminUser])
    def toggle_availability(self, request, pk=None):
        room = self.get_object()
        room.IsAvailable = not room.IsAvailable
        room.save()
        status_text = "available" if room.IsAvailable else "not available"
        return Response({"status": f" {status_text}"})



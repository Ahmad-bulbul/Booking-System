from django.shortcuts import render
from .models import booking
from .serializers import bookingserializer
from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import action

# Create your views here.

class bookingviewset(viewsets.ModelViewSet):
    queryset = booking.objects.all()
    serializer_class = bookingserializer
    permission_classes = [permissions.IsAuthenticated]



    def get_queryset(self):
        user = self.request.user

        if user.role == "admin" or user.role == "staf":
            return booking.objects.all()


        return booking.objects.filter(user=user)
    


    def perform_create(self, serializer):
        serializer.save(user = self.request.user)



    @action(detail=True, methods=["post"])
    def cancel(self, request, pk=None):
        booking = self.get_object()
   
        if booking.user != request.user and request.user.role == "customer":
            return Response({"error": "you dont have the validation to do this"}, status=status.HTTP_403_FORBIDDEN)
        
        booking.status = "cancelled"
        booking.save()
        return Response({"status": "done"})    

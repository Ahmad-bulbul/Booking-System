from django.shortcuts import render
from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import hotel
from .serializers import hotelserializer


class HotelViewSet(viewsets.ModelViewSet):
    queryset = hotel.objects.all()
    serializer_class = hotelserializer

    
    def get_permissions(self):
        user = self.request.user
        if self.action in ["create", "update", "partial_update", "destroy", "update_rating"]:
            return [permissions.IsAdminUser()]
        return [permissions.AllowAny()]

    @action(detail=True, methods=["post"], permission_classes=[permissions.IsAdminUser])
    def update_rating(self, request, pk=None):
        hotel = self.get_object()
        new_rating = request.data.get("rating")

        try:
            new_rating = float(new_rating)
        except (TypeError, ValueError):
            return Response({"error": "قيمة التقييم غير صحيحة."}, status=status.HTTP_400_BAD_REQUEST)

        if not 0 <= new_rating <= 5:
            return Response({"error": "التقييم يجب أن يكون بين 0 و 5."}, status=status.HTTP_400_BAD_REQUEST)

        hotel.rating = new_rating
        hotel.save()
        return Response({"status": "تم تحديث التقييم بنجاح", "rating": hotel.rating})


from rest_framework import serializers
from .models import hotel



class hotelserializer(serializers.ModelSerializer):

    class Meta:
        model = hotel
        fields = ["id", "name", "location", "description", "rating"]
        read_only_fields = ["id", "rating"]  # لأن التقييم يُحسب عادةً من المراجعات
    
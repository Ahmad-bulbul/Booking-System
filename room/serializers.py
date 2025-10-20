
from rest_framework import serializers
from .models import room



class roomserializer(serializers.ModelSerializer):
    class Meta:
        model = room
        fields = "__all__"
        read_only_fields = ["id"]
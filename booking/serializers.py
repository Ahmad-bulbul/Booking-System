from rest_framework import serializers
from .models import booking




class bookingserializer(serializers.ModelSerializer):


    user = serializers.StringRelatedField(read_only=True) 


    class Meta:
        model = booking
        fields = ["id","user","room","CheckIn","CheckOut","status"]
        read_only_fields  =["user","status"]
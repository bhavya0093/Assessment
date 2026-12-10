from rest_framework import serializers
from .models import Doctor


class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = ['id', 'name', 'specialization', 'city']

    # custom field level validation (validate_<fieldname>)
    def validate_name(self, value):
        if value.strip() == "":
            raise serializers.ValidationError("Name cannot be empty.")
        if any(ch.isdigit() for ch in value):
            raise serializers.ValidationError("Name cannot contain numbers.")
        return value

    def validate_city(self, value):
        if value.strip() == "":
            raise serializers.ValidationError("City cannot be empty.")
        return value

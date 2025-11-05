from rest_framework import serializers
from .models import Employee


def get_name(obj):
    return f"{obj.first_name}"


class EmployeeSerializer(serializers.ModelSerializer):

    addresses = serializers.ListField(
        child=serializers.CharField(allow_blank=False),
        allow_empty=True,
        required=False
    )

    class Meta:
        model = Employee
        fields = ["id", "first_name", "last_name", "email", "addresses"]

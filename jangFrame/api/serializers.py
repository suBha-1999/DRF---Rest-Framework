from rest_framework import serializers
from Teapp.models import TeaTypes
from employees.models import Employee

class TeaSerializer(serializers.ModelSerializer):
    class Meta:
        model = TeaTypes
        fields = "__all__" 


class EmployeeSerialiser(serializers.ModelSerializer):
    class Meta:
        model = Employee
        field = "__all__"
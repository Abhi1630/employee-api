from django.shortcuts import render

from rest_framework import viewsets, permissions
from rest_framework.response import Response
from .models import Employee
from .serializer import EmployeeSerializer
from rest_framework import filters

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [filters.SearchFilter]
    search_fields = ['email', 'first_name', 'last_name']



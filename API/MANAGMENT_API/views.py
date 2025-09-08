from django.shortcuts import render
from rest_framework import viewsets
from .models import CarItems
from .serializer import CarItemSerializer


# Create your views here.
class CarItemView(viewsets.ModelViewSet):
    queryset = CarItems.objects.all()
    serializer_class = CarItemSerializer

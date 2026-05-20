from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import Vegetable, Fruit, Sweet
from .serializers import (
    VegetableSerializer,
    FruitSerializer,
    SweetSerializer
)


class VegetableViewSet(viewsets.ModelViewSet):
    queryset = Vegetable.objects.all()
    serializer_class = VegetableSerializer


class FruitViewSet(viewsets.ModelViewSet):
    queryset = Fruit.objects.all()
    serializer_class = FruitSerializer


class SweetViewSet(viewsets.ModelViewSet):
    queryset = Sweet.objects.all()
    serializer_class = SweetSerializer

from django.shortcuts import render
from app.models import Staff
from app.ser import myserializers
from rest_framework.generics import ListCreateAPIView

class Myclassview(ListCreateAPIView):
    queryset = Staff.objects.all()
    serializer_class = myserializers

    
from django.shortcuts import render
from rest_framework import viewsets
from .models import Message
from .serializers import MessageSerializer
from .models import Logins
from .serializers import LoginSerializer

# Create your views here.
class MessageViewSet(viewsets.ModelViewSet):
    queryset = Message.objects.all()
    serializer_class = MessageSerializer

class LoginsViewSet(viewsets.ModelViewSet):
    queryset = Logins.objects.all()
    serializer_class = LoginSerializer
    
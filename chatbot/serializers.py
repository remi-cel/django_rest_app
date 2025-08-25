from rest_framework import serializers
from .models import Message
from .models import Logins
class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = ['id', 'text', 'chatbot_response', 'created_at','label']
class LoginSerializer(serializers.ModelSerializer):
    class Meta:
        model = Logins
        fields = ['id', 'username', 'login_time']
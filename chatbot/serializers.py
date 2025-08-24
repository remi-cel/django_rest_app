from rest_framework import serializers
from .models import Message
class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = ['id', 'text', 'chatbot_response', 'created_at']
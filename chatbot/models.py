from django.db import models

# Create your models here.
class Message(models.Model):
    text = models.TextField()
    label=models.CharField(max_length=100,default='general')
    chatbot_response = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title
class Logins(models.Model):
    username = models.CharField(max_length=150)
    login_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username
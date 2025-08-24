from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),  # DRF API routes
    path('post_app/', include('post_app.urls')),  # Post app routes
    path('chatbot/', include('chatbot.urls')),  # Chatbot app routes
]

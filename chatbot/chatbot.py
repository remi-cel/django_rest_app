# Anywhere: management command, script, notebook, view...
from chatbot.models import Message

data = Message.objects.all()
pairs = [(msg.text, msg.chatbot_response) for msg in data]
print(pairs)
from django.db import models
from django.contrib.auth.models import User
from items.models import Item

class Conversation(models.Model):
    item       = models.ForeignKey(Item, on_delete=models.CASCADE, related_name='conversations')
    starter    = models.ForeignKey(User, on_delete=models.CASCADE, related_name='started_conversations')
    receiver   = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_conversations')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('item', 'starter', 'receiver')

    def __str__(self):
        return f"Conv about '{self.item.title}'"

class Message(models.Model):
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name='messages')
    sender       = models.ForeignKey(User, on_delete=models.CASCADE)
    body         = models.TextField()
    timestamp    = models.DateTimeField(auto_now_add=True)
    is_read      = models.BooleanField(default=False)

    def __str__(self):
        return f"Msg from {self.sender} at {self.timestamp:%H:%M}"
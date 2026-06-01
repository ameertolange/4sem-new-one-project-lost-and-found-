from django.db import models
from django.contrib.auth.models import User

class Item(models.Model):
    STATUS_CHOICES = [('LOST', 'Lost'), ('FOUND', 'Found')]
    CATEGORY_CHOICES = [
        ('electronics', 'Electronics'),
        ('clothing', 'Clothing'),
        ('documents', 'Documents'),
        ('keys', 'Keys'),
        ('bag', 'Bag / Wallet'),
        ('other', 'Other'),
    ]

    title         = models.CharField(max_length=200)
    description   = models.TextField()
    category      = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    status        = models.CharField(max_length=5, choices=STATUS_CHOICES)
    location      = models.CharField(max_length=200)
    date_reported = models.DateField(auto_now_add=True)
    date_occurred = models.DateField()
    photo         = models.ImageField(upload_to='items/', blank=True, null=True)
    reported_by   = models.ForeignKey(User, on_delete=models.CASCADE, related_name='items')
    is_resolved   = models.BooleanField(default=False)

    def __str__(self):
        return f"[{self.status}] {self.title}"
# models.py
from django.db import models

class Compliance(models.Model):
    compliance_number = models.CharField(max_length=50, unique=True)
    activity = models.TextField()
    
    FREQUENCY_CHOICES = [
        ('daily', 'Daily'),
        ('weekly', 'Weekly'),
        ('monthly', 'Monthly'),
        ('quarterly', 'Quarterly'),
        ('yearly', 'Yearly'),
        ('other', 'Other'),
    ]
    frequency = models.CharField(max_length=20, choices=FREQUENCY_CHOICES)
    target_date = models.DateField()
    action_taken = models.TextField(blank=True, null=True)
    recipients = models.TextField(help_text="Comma-separated list of recipients or roles")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.compliance_number} - {self.activity[:50]}"

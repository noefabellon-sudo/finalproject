from django.db import models

class Compliance(models.Model):
    compliance_number = models.CharField(max_length=255, null=True, blank=True)
    activity = models.CharField(max_length=255, null=True, blank=True)
    frequency = models.CharField(max_length=100, null=True, blank=True)
    target_date = models.DateField(null=True, blank=True)
    action_taken = models.TextField(blank=True, null=True)
    recipients = models.CharField(max_length=255)
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('overdue', 'Overdue'),
    ]
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    def __str__(self):
        return f"{self.compliance_number} - {self.activity}"

from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('jobseeker', 'Job Seeker'),
        ('hr', 'HR Professional')
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='jobseeker')

    def __str__(self):
        return f"{self.username} - ({self.role})"

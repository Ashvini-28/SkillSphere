
from django.db import models


class Skill(models.Model):

    STATUS_CHOICES = [
        ('Learning', 'Learning'),
        ('Completed', 'Completed'),
        ('Not Started', 'Not Started'),
    ]

    skill_name = models.CharField(max_length=100)

    category = models.CharField(max_length=100)

    description = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Not Started'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.skill_name

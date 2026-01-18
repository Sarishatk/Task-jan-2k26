from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class TaskModel(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    title = models.CharField(max_length=100)

    status = models.CharField(max_length=100,choices=[
        ('pending','Pending'),
        ('completed','Completed')
    
    ])

    description = models.CharField(max_length=200)

    created_at = models.DateField(auto_now_add=True)


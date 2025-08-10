from django.db import models
from django.utils import timezone
class Task(models.Model):
    id = models.BigAutoField(primary_key = True)
    name = models.CharField(max_length = 50)
    date = models.DateTimeField(default=timezone.localtime())
    status = models.BooleanField(default=False)

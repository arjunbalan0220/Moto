from django.db import models

from django.db import models

class Contactus(models.Model):
    uname=models.CharField(max_length=50)
    email=models.CharField(max_length=30)
    message=models.CharField(max_length=500)
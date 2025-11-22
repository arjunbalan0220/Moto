from django.db import models

class SellandBuy(models.Model):
    name=models.CharField(max_length=50)
    email=models.EmailField()
    phone=models.CharField(max_length=20)
    bikemodel=models.CharField(max_length=100)
    year=models.CharField(max_length=20)
    price=models.CharField(max_length=20)
    description=models.CharField(max_length=300)
    image=models.ImageField(upload_to="img/")
    def __str__(self):
        return self.name

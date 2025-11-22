from django.db import models



class BikeView(models.Model):
    vname=models.CharField(max_length=100)
    compname=models.CharField(max_length=100)
    EngineCapacity=models.CharField(max_length=100)
    mileage=models.CharField(max_length=100)
    image=models.ImageField(upload_to="img")
    def __str__(self):
        return self.vname
    ftcapacity=models.CharField(max_length=100)
    type=models.CharField(max_length=100)
    fuel=models.CharField(max_length=100)
    prize=models.IntegerField()
    power=models.CharField(max_length=100)
    torque=models.CharField(max_length=100)

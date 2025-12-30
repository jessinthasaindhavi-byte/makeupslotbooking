from django.db import models

# Create your models here.

class Service(models.Model):
    sname=models.CharField(max_length=100)
    sprice=models.IntegerField()
    img_url=models.URLField(blank=True, null=True)

    def __str__(self):
        return self.sname
    
class BookingDetails(models.Model):
    cname=models.CharField(max_length=100)
    cnumber = models.CharField(max_length=15)
    cservice=models.CharField(max_length=100)
    cvenue=models.TextField(max_length=500)
    cevent=models.TextField(null=True)
    cdate=models.DateField(null=True)
    slotfrom=models.TimeField()
    slotto=models.TimeField()
    
    def __str__(self):
        return self.cname
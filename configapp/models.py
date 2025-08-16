from django.db import models


class Viloyatlar(models.Model):
    title=models.CharField(max_length=50)
    aholisi=models.IntegerField()
    hokim=models.CharField(max_length=50)

    def str(self):
        return self.title
    
class Tumanlar(models.Model):
    title = models.CharField(max_length=50)
    hokim = models.CharField(max_length=50)
    aholisi = models.IntegerField()
    viloyat = models.ForeignKey(Viloyatlar, on_delete=models.CASCADE)
    def str(self):
        return self.title


class Qishloqlar(models.Model):
    title = models.CharField(max_length=50)
    manzil=models.TextField(blank=True)
    aholisi = models.IntegerField()
    mahallalar_soni=models.IntegerField()
    tuman = models.ForeignKey(Tumanlar, on_delete=models.CASCADE)

    def str(self):
        return self.title






# Create your models here.

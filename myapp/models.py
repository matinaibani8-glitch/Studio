from django.db import models

# Create your models here.
class usdata(models.Model):
    created = models.DateTimeField(auto_now_add=True)
    firstname = models.CharField(max_length=20)
    lastname = models.CharField(max_length=20)
    email = models.EmailField()
    password = models.CharField(max_length=15)
    city = models.CharField(max_length=20)
    state = models.CharField(max_length=20)
    number = models.BigIntegerField()

    def __str__(self):
        return self.firstname

class con(models.Model):
    created = models.DateTimeField(auto_now_add=True)
    name = models.CharField(max_length=20)
    email = models.EmailField()
    sub = models.CharField(max_length=50)
    msg = models.CharField(max_length=500)

    def __str__(self):
        return self.name

from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=100,verbose_name="Name",unique=True)
    university_id = models.IntegerField(verbose_name='University ID',unique=True)
    national_id = models.IntegerField(verbose_name='National ID',unique=True)
    mobile = models.CharField(max_length=10,verbose_name='Mobile Number',unique=True)
    address = models.CharField(max_length=150,verbose_name='Address')
    date_of_birth = models.DateField(verbose_name='Date of Birth')
    image = models.ImageField(upload_to='students/',verbose_name='Image')
    def __str__(self):
        return self.name
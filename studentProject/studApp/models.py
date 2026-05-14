from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    email=models.EmailField()
    age=models.IntegerField()
    dob=models.DateField()



# py manage.py makemigrations
# py manage.py migrate

#day 4
#insert into students=(cols)values()
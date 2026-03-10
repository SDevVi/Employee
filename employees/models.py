
from django.db import models

class Employee(models.Model):

    emp_id = models.IntegerField()
    emp_name = models.CharField(max_length=50)
    email = models.EmailField()
    phone_number = models.CharField(max_length=15)
    designation = models.CharField(max_length=100)
    salary = models.IntegerField()
    image = models.ImageField(upload_to="employee_images")


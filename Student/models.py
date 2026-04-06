from django.db import models
from django.core.validators import RegexValidator, EmailValidator



# Create your models here.

class Student(models.Model):
    full_name=models.CharField(max_length=100)
    email=models.EmailField(unique=True,validators=[EmailValidator()])
    

from django.db import models

# Create your models here.
CATEGORY_CHOICES=[('Food','Food'),('Health','Health'),('Travel','Travel'),('Grocery','Grocery'),('Other','Other')]

class Expense(models.Model):
    title=models.CharField(max_length=100)
    category=models.CharField(max_length=100,choices=CATEGORY_CHOICES)
    amount=models.IntegerField()
    date=models.DateField()
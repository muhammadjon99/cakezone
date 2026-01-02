from django.db import models
from datetime import date
# Create your models here.
class Home(models.Model):
    name = models.CharField(max_length=100)
    content = models.TextField()
    title = models.CharField(max_length=100)
    img = models.ImageField(upload_to='home/')

    def __str__(self):
        return self.name


class About(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=100)
    content = models.TextField()
    img = models.ImageField(upload_to='about/')

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Ishchi(models.Model):
    name = models.CharField(max_length=100)
    content = models.TextField()
    img = models.ImageField(upload_to='ishchi/')
    start_year = models.IntegerField()

    def tajriba(self):
        return date.today().year - self.start_year

    def __str__(self):
        return self.name


class Contact(models.Model):
    name = models.CharField(max_length=100)
    img = models.ImageField(upload_to='contact/')
    subject = models.CharField(max_length=100)
    message = models.TextField()

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=100)
    img = models.ImageField(upload_to='product/')
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    price = models.FloatField()
    
    def __str__(self):
        return self.name
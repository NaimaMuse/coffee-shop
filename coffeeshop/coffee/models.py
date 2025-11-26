from django.db import models
from django.contrib.auth.models import User


class hot_coffee(models.Model):
    name = models.CharField(max_length=20)
    price = models.DecimalField(max_digits=20,decimal_places=2)
    rating = models.CharField(max_length=12)
    ch_image = models.ImageField(upload_to='images',blank=True,null=True)


    def __str__(self):
        return self.name


class Order(models.Model):
    coffee = models.ForeignKey(hot_coffee, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    order_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order of {self.quantity} {self.coffee.name}(s)"


class iced_coffee(models.Model):
    name = models.CharField(max_length=20)
    price = models.DecimalField(max_digits=20,decimal_places=2)
    rating = models.CharField(max_length=12)
    ch_image = models.ImageField(upload_to='images',blank=True,null=True)

class contact_us(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message =models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Booking(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    date = models.DateField()
    time = models.TimeField()
    number_of_people = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.name} - {self.date} {self.time}"
    

# class staff(models.Model):
#     name = models.CharField(max_length=100)
#     shift = models.CharField(max_length=100)
 

#     def __str__(self):
#         return self.title
# Create your models here.

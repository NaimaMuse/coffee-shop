from django.contrib import admin
from .models import hot_coffee,iced_coffee,Booking,contact_us

admin.site.register(contact_us)
# admin.site.register(Order)


class hot_coffee_admin(admin.ModelAdmin):
    list_display =('name','price','rating')
admin.site.register(hot_coffee,hot_coffee_admin)

class iced_coffee_admin(admin.ModelAdmin):
    list_display =('name','price','rating')

admin.site.register(iced_coffee,iced_coffee_admin)

class Booking_admin(admin.ModelAdmin):
    list_display =('name','email','phone','date','time','number_of_people')


admin.site.register(Booking,Booking_admin)

# admin.site.register(contact_us)




# Register your models here.

# admin = coffee
# pass = 123

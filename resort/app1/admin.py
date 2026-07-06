from django.contrib import admin
from .models import *
admin.site.register([user_register,login,package,booking,payment,PasswordReset,review,product,add_cart,shipping,paymentcart])


# Register your models here.

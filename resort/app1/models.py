from django.db import models

#User Register
class user_register(models.Model):
    name=models.CharField(max_length=60)
    email=models.EmailField()
    phone=models.IntegerField()
    username=models.CharField()
    password=models.CharField(max_length=60)

#User Login
class login(models.Model):
    username=models.CharField(max_length=60)
    password=models.CharField(max_length=60)

#Packages
class package(models.Model):
    package_name=models.CharField(max_length=60)
    price=models.IntegerField()
    persons=models.IntegerField()
    duration=models.CharField(max_length=60)
    include=models.TextField()
    photo=models.FileField()
    description=models.TextField()


#Package Booking
class booking(models.Model):
    customer_name=models.CharField(max_length=60)
    booking_date=models.DateField()
    phone=models.IntegerField()
    email=models.EmailField()
    package=models.CharField(max_length=60,blank=True,null=True)
    checkin=models.DateField()
    checkout=models.DateField()
    persons=models.IntegerField()
    amount=models.IntegerField()
    days=models.IntegerField()
    action=models.CharField(max_length=60,default='pending')

#Payment
class payment(models.Model):
    package_details=models.ForeignKey(package,on_delete=models.CASCADE)
    customer=models.ForeignKey(user_register,on_delete=models.CASCADE)
    booking_details=models.ForeignKey(booking,on_delete=models.CASCADE)
    payment_status = models.CharField(max_length=50, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

#Reviews
class review(models.Model):
    username= models.CharField(max_length=50)
    rating=models.IntegerField()
    comments=models.TextField()
    photo = models.FileField(null=True)

#Product Purchase
class product(models.Model):
    photo = models.FileField()
    stock=models.IntegerField()
    category=models.CharField(max_length=60)
    quantity=models.IntegerField()
    price=models.IntegerField()
    description = models.TextField()
    name = models.CharField(max_length=60)

    def __str__(self):
        return self.name

#product purchase
# class product_order(models.Model):
#     product_details = models.ForeignKey(product,on_delete=models.CASCADE)
#     customer = models.ForeignKey(user_register,on_delete=models.CASCADE)
#     created_at = models.DateTimeField(auto_now_add=True)
#     quantity = models.IntegerField(default=1)
#     total_price = models.IntegerField()


#Add cart
class add_cart(models.Model):
    customer = models.ForeignKey(user_register,on_delete=models.CASCADE)
    product = models.ForeignKey(product,on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    total_price = models.IntegerField()


#Shipping
class shipping(models.Model):
    customer = models.ForeignKey(user_register,on_delete=models.CASCADE)
    house_name=models.CharField(max_length=60)
    flat_no=models.CharField(max_length=60)
    street=models.CharField(max_length=60)
    address=models.TextField(max_length=60)
    state=models.CharField(max_length=60)
    city=models.CharField(max_length=60)
    country=models.CharField(max_length=60)
    postal_code = models.CharField(max_length=60)

#Paymentcart
class paymentcart(models.Model):
    customer = models.ForeignKey(user_register,on_delete=models.CASCADE)
    product_details = models.ForeignKey(product,on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    shipping_details = models.ForeignKey(shipping,on_delete=models.CASCADE)
    payment_status=models.CharField(max_length=60, default='pending')

#Forgot Password
class PasswordReset(models.Model):
    user_register=models.ForeignKey(user_register,on_delete=models.CASCADE)
    token=models.CharField(max_length=4)


# Create your models here.

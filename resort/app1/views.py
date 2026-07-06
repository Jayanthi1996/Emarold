from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.template.defaulttags import comment

from .models import *
from django.contrib import messages
from django.utils.crypto import get_random_string
from django.core.mail import send_mail
import razorpay
from datetime import datetime



#ONLINE RESORT BOOKING SYSTEM

def index(request):
    return render(request,'index.html')
#User Register
def user1(request):
    if request.method=='POST':
        a=request.POST['n1']
        b=request.POST['e1']
        p=request.POST['p1']
        u=request.POST['u1']
        s=request.POST['s1']
        if user_register.objects.filter(username=u).exists():
            return HttpResponse("user already exists")
        elif user_register.objects.filter(email=b).exists():
            return HttpResponse("email already exists")
        elif user_register.objects.filter(phone=p).exists():
            return HttpResponse("please enter a valid phone number")

        else:
            data=user_register.objects.create(name=a,email=b,phone=p,username=u,password=s)
            data1=login.objects.create(username=u,password=s)
            data.save()
            data1.save()
            print("saved")
            return render(request,'login.html',{'msg':'Register successfully'})

    return render(request,'register.html')

#User and Admin dashboard
def profile(request):
    if 'u_id' in request.session:
        user_count = user_register.objects.count()
        return render(request, 'home.html', {'user_count':user_count})

    if 'a_id' in request.session:
        user_count = user_register.objects.count()
        return render(request, 'dashboard.html',{'user_count':user_count})
    else:
        return render(request,'index.html')

#User and Admin login
def login1(request):
    if request.method=='POST':
        username = request.POST['u1']
        password=request.POST['s1']
        if username=='Admin' and password=='Admin@123':
            request.session['a_id'] = username
            return redirect(profile)
        else:

            try:
                data=login.objects.get(username=username)
                if data.password==password:
                    request.session['u_id'] = username  #session created
                    return redirect(profile)
                else:
                    return HttpResponse("password incorrect")
            except Exception as k:
                return HttpResponse(k)
    return render(request,'login.html')

def view_user(request):
    data=user_register.objects.all()
    return render(request,'view_user.html',{'data':data})

#Resort Video
def video(request):
    return render(request,'video.html')

#package+Add(PACKAGE DETAILS)
def package1(request):
    if request.method=='POST':
        package_name=request.POST['p1']
        price=request.POST['s1']
        persons=request.POST['n1']
        duration=request.POST['d1']
        include=request.POST.getlist('i1')
        photo=request.FILES['img']
        description=request.POST['d2']

        data=package.objects.create(package_name=package_name,price=price,persons=persons,duration=duration,include=include,photo=photo,description=description)
        data.save()

        return redirect(packdisplay)

    return render(request,'package_add.html')

#package display
def packdisplay(request):
    data = package.objects.all()
    for i in data:
        print(type(i.include))
    return render(request, 'package_dis.html', {'data': data})

#package delete
def packdelete(request,id):
        data=package.objects.get(id=id)
        data.delete()
        return redirect(packdisplay)
#Package update
def packupdate(request, id):

    data1 = package.objects.get(id=id)

    if request.method == 'POST':

        data1.package_name = request.POST['n1']
        data1.price = request.POST['s1']
        data1.persons = request.POST['p1']
        data1.duration = request.POST['d1']
        data1.include = request.POST['i1']

        if 'img' in request.FILES:
            data1.photo = request.FILES['img']

        data1.save()

        return redirect(packdisplay)

    return render(request, 'package_update.html', {'data1': data1})

#Package view
def viewplan(request):
    data=package.objects.all()
    return render(request,'plan.html',{'data':data})

#Description
def descrip1(request,name):
    if name == "single":
        data = package.objects.filter(package_name="single")
    elif name=="family":
        data = package.objects.filter(package_name="family")
    elif name=="couple":
        data = package.objects.filter(package_name="couple")
    else:
        return render(request, 'pack_descrip.html')
    return render(request,'pack_descrip.html',{'data':data})

#photos
def photo1(request):
        return render(request,'photos.html')
#Reviews
def review1(request):
    if request.method == "POST":
        comment = request.POST['c1']
        rating=request.POST['r1']
        print(rating)
        u = request.session['u_id']
        photo = request.FILES.get('img')
        data = review.objects.create(username=u,comments=comment,rating=rating,photo=photo)
        data.save()
        return render(request,'home.html',{'data':data})
    return render(request,'reviews.html')

def reviewdisplay(request):
    data = review.objects.all()
    print(data)
    # for i in data:
    print(data)
    total_reviews =data.count()

    five_star = data.filter(rating=5).count()
    four_star = data.filter(rating=4).count()
    three_star =data.filter(rating=3).count()
    two_star = data.filter(rating=2).count()
    one_star = data.filter(rating=1).count()

    average = 0

    if total_reviews > 0:
        total = 0

        for r in data:
            total += r.rating

        average = total / total_reviews

    data1= {
        'reviews': data,
        'average': round(average, 1),
        'total_reviews': total_reviews,
        'five_star': five_star,
        'four_star': four_star,
        'three_star': three_star,
        'two_star': two_star,
        'one_star': one_star,
    }

    return render(request, 'review_dis.html', {'data1': data1,'data':data})




#package booking
# def booking1(request,id):
#     pack = package.objects.get(id=id)
#     if request.method=='POST':
#         customer_name=request.POST['n1']
#         booking_date=request.POST['d1']
#         phone=request.POST['p1']
#         email=request.POST['e1']
#         pack_name=request.POST['k1']
#         checkin=request.POST['c1']
#         checkout=request.POST['o1']
#         persons=int(request.POST['s1'])
#
#         #  convert string to date
#         checkin_date = datetime.strptime(checkin, "%Y-%m-%d").date()
#         checkout_date = datetime.strptime(checkout, "%Y-%m-%d").date()
#
#         #  calculate days
#         total_days = (checkout_date - checkin_date).days
#         # safety check
#         if total_days <= 0:
#             return render(request, 'booking.html', {'error': 'Invalid dates'})
#
#         #  package price (example)
#         price_per_day = pack.price
#
#         #  total amount
#         total_amount = total_days * price_per_day * persons
#
#
#
#         data=booking.objects.create(customer_name=customer_name,booking_date=booking_date,phone=phone,email=email,package=pack_name,checkin=checkin,checkout=checkout,persons=persons,action='pending')
#         data.save()
#         return render(request,'payment.html',{
#                 'days': total_days,
#                 'amount': total_amount,
#             'pack':pack,'booking_date':booking_date
#             })
#     return render(request,'booking.html',{'pack':pack})



#BOOKING DETAILS
#Booking display Admin
def bookdisplay(request):
    data=booking.objects.all()
    for i in data:
        print(i.customer_name)
    return render(request,'bookdis_request.html',{'data':data})

#Booking delete/(Reject)
def bookdelete(request,id):
    data=booking.objects.get(id=id)
    data.delete()
    user_email = data.email
    send_mail('Booking cancelled', 'The booking was cancelled due to unavailable rooms.', 'settings.EMAIL_HOST_USER',
              [user_email], fail_silently=False)
    # return render(request, 'emailsent.html')
    return redirect(bookdisplay)

#Booking update/(Accept)
def bookupdate(request,id):
    data=booking.objects.get(id=id)
    data.action='accepted'
    data.save()
    user_email = data.email
    send_mail('Booking successful','Your booking has been accepted successfully!', 'settings.EMAIL_HOST_USER',
              [user_email], fail_silently=False)
    # return render(request, 'emailsent.html')

    return redirect(bookdisplay)

#Booking Payment User
def bookingdisplay(request):
    data=booking.objects.all()
    for i in data:
        print(i.customer_name)
    return render(request,'bookingdetails.html',{'data':data})

# BOOKING + CREATE RAZORPAY ORDER
def booking1(request, id):
    pack = package.objects.get(id=id)

    if request.method == 'POST':
        customer_name = request.POST['n1']
        booking_date = request.POST['d1']
        phone = request.POST['p1']
        email = request.POST['e1']
        checkin = request.POST['c1']
        checkout = request.POST['o1']
        persons = int(request.POST['s1'])


        # Convert date
        checkin_date = datetime.strptime(checkin, "%Y-%m-%d").date()
        checkout_date = datetime.strptime(checkout, "%Y-%m-%d").date()

        total_days = (checkout_date - checkin_date).days

        if total_days <= 0:
            return render(request, 'booking.html', {'error': 'Invalid dates', 'pack': pack})

        # Calculate amount
        price_per_day = int(pack.price)
        total_amount = total_days * price_per_day * persons

        # Save booking
        book = booking.objects.create(
            customer_name=customer_name,
            booking_date=booking_date,
            phone=phone,
            email=email,
            package=pack.package_name,
            checkin=checkin,
            checkout=checkout,
            persons=persons,
            amount=total_amount,
            days=total_days,
            action='pending'

        )

        # Razorpay client
        # client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
        order_currency = 'INR'
        client = razorpay.Client(
            auth=("rzp_test_SROSnyInFv81S4", "WIWYANkTTLg7iGbFgEbwj4BM"))

        # Create order
        order = client.order.create({
            'amount': total_amount * 100,  # paisa
            'currency': 'INR',
            'payment_capture': 1
        })

        context = {
            'order_id': order['id'],
            'amount': total_amount,
            'pack': pack,
            'booking_id': book.id,
            'razorpay_key':'rzp_test_SROSnyInFv81S4',

            # customer details
            'name': customer_name,
            'email': email,
            'phone': phone,

            # booking details
            'days': total_days
        }

        url = '/'
        msg = '''<script>alert('payment not allowed.. your in processing')
                        window.location='%s'</script>''' % (url)
        user_email = email
        send_mail('Dear Admin', 'A new booking has been received from a customer.Please check the booking details.',
                  'settings.EMAIL_HOST_USER',
                  [user_email], fail_silently=False)
        # return render(request, 'emailsent.html')

        return HttpResponse(msg)


    return render(request, 'booking.html', {'pack': pack})

#payment
def payment1(request, id):

    book = booking.objects.get(id=id)
    client = razorpay.Client(
    auth=("rzp_test_SROSnyInFv81S4", "WIWYANkTTLg7iGbFgEbwj4BM"))
    order_amount=int(book.amount*100)
    order_currency = 'INR'
    order=client.order.create({
        'amount':order_amount,
        'currency':order_currency,
        'payment_capture': '1'
    })

    context = {

        'book': book,
        'order_id': order['id'],
        'amount': order_amount,
    }
    return render(request, 'payment.html', context)

#Payment Success
from django.views.decorators.csrf import csrf_exempt
@csrf_exempt
def final_pay_success(request):
    if request.method == "POST":
        booking_id = request.POST.get('booking_id')
        book=booking.objects.get(id=booking_id)

        #create payment record
        payment.objects.create(
            package_details=package.objects.get(package_name=book.package),
            customer=user_register.objects.get(email=book.email),
            booking_details=book,
            payment_status="success"
        )
        #update Booking status
        book.action="paid"
        book.save()
        return render(request,'payment_success.html',{"payment_success":True})



def about1(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        print(name, email, message)  # check in terminal

    return render(request, 'about.html')
#Rooms
def room(request):
    if request.method == "POST":
        return render(request,'rooms.html')
    return render(request,'rooms.html')

#Events
def event(request):
    if request.method == "POST":
        return render(request,'events.html')
    return render(request,'events.html')

#contact
def contact1(request):
    if request.method == "POST":
        return render(request,'contact.html')
    return render(request,'contact.html')

#Reservation
def reserve1(request):
    if request.method == "POST":
        return render(request,'reservation.html')
    return render(request,'reservation.html')





#PRODUCT DETAILS
#Product Add
def product1(request):
    if request.method == "POST":
        name = request.POST['f1']
        price = request.POST['p1']
        quantity = request.POST['q1']
        description = request.POST['d1']
        photo = request.FILES.get('img')
        stock = request.POST['s1']
        category = request.POST['c1']
        data=product.objects.create(name=name,price=price,quantity=quantity,description=description,photo=photo,stock=stock,category=category)
        data.save()
        return redirect(profile)
    return render(request,'product.html')

#order purchase
def order_product(request, id):
    user = user_register.objects.get(id=request.session['u_id'])
    pro = product.objects.get(id=id)
    quantity = 1
    total = int(product.price) * quantity
    paymentcart.create(product_details=pro,customer=user,quantity=quantity,total_price=total).save()

    return redirect(profile)

#Add to cart
def addcart(request,id):
    user = user_register.objects.get(username=request.session['u_id'])
    pro = product.objects.get(id=id)
    if add_cart.objects.filter(customer=user,product=pro).exists():
        messages.success(request,'You have successfully added to your cart.')
        return redirect(cartview)

    else:
        add_cart.objects.create(product=pro,customer=user,total_price=pro.price).save()
        return redirect(productview1,pro.category)
#Cartview
def cartview(request):
    user = user_register.objects.get(username=request.session['u_id'])
    data=add_cart.objects.filter(customer=user)
    total_quantity = 0
    grand_total = 0

    for i in data:
        total_quantity += i.quantity
        grand_total += i.total_price

    return render(request, 'cart_view.html',{ 'data': data,'total_quantity': total_quantity,'grand_total': grand_total})

#Cart Delete
def cartdelete(request, id):
    data = add_cart.objects.get(id=id)
    data.delete()
    return redirect(cartview)

def increment(request,id):
    cart = add_cart.objects.get(id=id)
    cart.quantity += 1
    p=cart.quantity *cart.product.quantity
    if p<=cart.product.stock:
        cart.total_price = cart.quantity * cart.product.price
        cart.save()
        return redirect(cartview)
    else:
        messages.error(request, "Out oF Stock!")
        user_email = 'jayanthin7146@gmail.com'
        send_mail('Dear Admin', 'A product is currently out of stock.Please refill the stock at the earliest.',
                  'settings.EMAIL_HOST_USER',
                  [user_email], fail_silently=False)
        # return render(request, 'emailsent.html')

        return redirect(cartview)

def decrement(request,id):
    cart = add_cart.objects.get(id=id)

    if cart.quantity > 1:
        cart.quantity -= 1
        cart.total_price = cart.quantity * cart.product.price
        cart.save()

    return redirect(cartview)

#Shippig details
def shipping1(request):
    user = user_register.objects.get(username=request.session['u_id'])
    data = add_cart.objects.filter(customer=user)
    if request.method == "POST":
        house_name= request.POST['h1']
        flat_no= request.POST['a1']
        street = request.POST['s1']
        address=request.POST['d1']
        state = request.POST['t1']
        city = request.POST['c1']
        country = request.POST['o1']
        pincode = request.POST['p1']
        data=shipping.objects.create(customer=user,house_name=house_name,flat_no=flat_no,street=street,address=address,state=state,city=city,country=country,postal_code=pincode)
        data.save()
        return redirect(paymentcart1)
    total_quantity = 0
    grand_total = 0

    for i in data:
        total_quantity += i.quantity
        grand_total += i.total_price
    return render(request,'shipping.html',{'user':user,'data':data,'grand_total':grand_total})

#Product display
def productdisplay(request):
    data=product.objects.all()
    for i in data:
        print(i.name)
    return render(request,'product_dis.html',{'data':data})

#product delete
def productdelete(request,id):
        data=product.objects.get(id=id)
        data.delete()
        return redirect(productdisplay)

#Product update
def productupdate1(request, id):

    data1 = product.objects.get(id=id)

    if request.method == "POST":

        data1.name = request.POST['n1']
        data1.price = request.POST['p1']
        data1.quantity = request.POST['q1']
        data1.stock = request.POST['s1']
        data1.description = request.POST['d1']

        if 'img' in request.FILES:
            data1.photo = request.FILES['img']

        data1.save()

        return redirect(productdisplay)

    return render(request, 'productupdate.html', {'data1': data1})

#Product view
def productview1(request, category):
    data = product.objects.filter(category=category)
    print(data)
    return render(request, 'product_user.html', {'data': data})


#Product Payment
def paymentcart1(request):
    user = user_register.objects.get(username=request.session['u_id'])
    data = add_cart.objects.filter(customer=user)
    total_quantity = 0
    grand_total = 0
    for i in data:
        total_quantity += i.quantity
        grand_total += i.total_price*100

    order_currency = 'INR'
    client = razorpay.Client(
    auth=("rzp_test_SROSnyInFv81S4", "WIWYANkTTLg7iGbFgEbwj4BM"))

    return render(request, "paymentcart.html",{'amount':grand_total,'user':user})

#Product Payment Success
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render

@csrf_exempt
def final_pay_success_product(request):

    if request.method == "POST":

        uid = request.POST.get('uid')

        # get user object
        user = user_register.objects.get(username=uid)

        # cart items
        data = add_cart.objects.filter(customer=user)


        # single shipping object
        shipping_data = shipping.objects.filter(customer=user).first()

        for i in data:
            paymentcart.objects.create(
                product_details=i.product,
                customer=user,
                shipping_details=shipping_data,
                payment_status="success"
            )
            p = i.product.quantity*i.quantity
            pro = i.product
            pro.stock = pro.stock- p
            print(pro.stock)
            pro.save()

        data.delete()
    return render(request, 'payament_success_product.html', {"payment_success": True})




#forgot password
def forgot_password(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        try:
            u = user_register.objects.get(email=email)
        except Exception as e:
            print(e)
            messages.info(request,"Email id not registered")
            return redirect(forgot_password)
        # Generate and save a unique token
        token = get_random_string(length=4)
        PasswordReset.objects.create(user_register=u, token=token)

        # Send email with reset link
        reset_link = f'http://127.0.0.1:5509/reset/{token}'
        try:
            send_mail('Reset Your Password', f'Click the link to reset your password: {reset_link}','settings.EMAIL_HOST_USER', [email],fail_silently=False)
            # return render(request, 'emailsent.html')
        except:
            messages.info(request,"Network connection failed")
            return redirect(forgot_password)

    return render(request, 'forgot.html')

#reset password
def reset_password(request, token):
    # Verify token and reset the password
    password_reset = PasswordReset.objects.get(token=token)
    # usr = user.objects.get(id=password_reset.user_id)
    if request.method == 'POST':
        new_password = request.POST.get('newpassword')
        repeat_password = request.POST.get('cpassword')
        if repeat_password == new_password:
            u = password_reset.user_register.username
            login.objects.filter(username=u).update(password=new_password)

            # password_reset.user.password=new_password
            # password_reset.user.save()
            # # password_reset.delete()
            return redirect(login1)
    return render(request, 'reset.html',{'token':token})



#logout session
def logout(request):
    if 'u_id' in request.session or 'a_id' in request.session:
        request.session.flush()
        return redirect(profile)



# Create your views here.

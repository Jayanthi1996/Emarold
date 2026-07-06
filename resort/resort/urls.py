"""
URL configuration for resort project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app1 import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.profile),
    path('user', views.user1),


    path('login',views.login1),
    path('logout',views.logout),

    path('plan1',views.viewplan),
    path('packadd',views.package1),
    path('packdisplay',views.packdisplay),
    path('packdelete/<int:id>',views.packdelete),
    path('update/<int:id>',views.packupdate),


    path('bookdisplay', views.bookdisplay, name='bookdisplay'),
    path('bookdelete/<int:id>', views.bookdelete, name='bookdelete'),
    path('bookupdate/<int:id>', views.bookupdate, name='bookupdate'),
    path('booking/<int:id>',views.booking1),
    path('payment/<int:id>',views.payment1),
    path('bookingdisplay',views.bookingdisplay,name='bookingdisplay'),


    path('productadd',views.product1),
    path('productdisplay',views.productdisplay),
    path('productdelete/<int:id>',views.productdelete,name='productdelete'),
    path('productupdate/<int:id>',views.productupdate1,name='productupdate'),
    path('productview/<str:category>/',views.productview1,name='productview'),


    path('order_product/<int:id>',views.order_product),
    path('addcart/<int:id>',views.addcart,name='addcart'),
    path('cartview',views.cartview,name='cartview'),
    path('cartdelete/<int:id>',views.cartdelete,name='cartdelete'),
    path('increment/<int:id>', views.increment),
    path('decrement/<int:id>', views.decrement),
    path('shipping',views.shipping1,name='shipping1'),
    path('paymentcart',views.paymentcart1,name='paymentcart1'),
    path('final_pay_success_product', views.final_pay_success_product, name='final_pay_success_product'),





    path('about/',views.about1),
    path('contact',views.contact1),
    path('rooms',views.room),
    path('events',views.event),
    path('reserve',views.reserve1),


    path('descrip/<name>',views.descrip1),
    path('photo',views.photo1),
    path('review',views.review1),
    path('reviewdisplay',views.reviewdisplay),



    path('forgot',views.forgot_password,name='forgot'),
    path('reset/<token>', views.reset_password,name='reset'),


    path('video',views.video),


    path('final_pay_success',views.final_pay_success,name='final_pay_success'),
    path('view_users',views.view_user,name='view_users'),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

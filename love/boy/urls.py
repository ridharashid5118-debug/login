from django.urls import path 
from . import views

urlpatterns = [
    path('home/',views.home ,name='home'),
    path('register/',views.register_page ,name='register_page'),
    path('',views.login_page ,name='login_page')
]

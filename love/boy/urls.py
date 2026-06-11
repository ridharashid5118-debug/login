from django.urls import path 
from . import views

urlpatterns = [
    path('home/', views.home, name='home'),
    path('register/', views.register_page, name='register_page'),
    path('', views.login_page, name='login_page'),
    path('create/', views.create_page, name='create_page'),
    path('edit/<int:id>/', views.edit_page, name='edit_page'),
    path('delete/<int:id>/', views.delete_page, name='delete_page'),
]

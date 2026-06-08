from django.urls import path,include
from .import views

urlpatterns = [
    path('',views.login_page,name='login_page'),
    path('register/',views.register,name='register'),
    path('dashboard/',views.dashboard,name='dashboard'),

]

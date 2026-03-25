from django.urls import path
from .views import register,verify_otp
from django.contrib.auth.views import LoginView,LogoutView

urlpatterns = [
    path('register/',register,name='register'),
    path('verify_otp/',verify_otp,name='verify_otp'),
    path('login/',LoginView.as_view(template_name='login.html'),name='login'),
    path('logout/',LogoutView.as_view(),name='logout'),
]
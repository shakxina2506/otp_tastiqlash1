from django.urls import path
from .views import home,post_yaratish,feedback,post
urlpatterns = [
    path('', home, name='home'),
    path('post_yaratish', post_yaratish, name='post_yaratish'),
    path('feedback', feedback, name='feedback'),
    path('post', post, name='post'),
]
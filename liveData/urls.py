from django.contrib import admin
from django.urls import path

from liveData import views

urlpatterns = [
    path('',views.home,name='home'),
    path('alert/',views.alert,name='alert'),
    path('refresh/',views.refresh,name='refresh'),
    path('callpy/',views.call_py,name='callpy')
]

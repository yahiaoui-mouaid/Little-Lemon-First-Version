from django.urls import path, include, re_path
from django.contrib import admin
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('about', views.about, name='about'),
    path('members', views.members, name='members'),
    path('menu', views.menu, name='menu'),
    path('login', views.form_view, name='login'),
    path('newdish', views.create_dish, name='newdish'),
    path('newcategory', views.create_category, name='newcategory'),
    path('onedish/<int:pk>', views.display_dish, name='onedish'),
    ]








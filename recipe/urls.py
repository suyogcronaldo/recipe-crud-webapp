from django.contrib import admin
from django.urls import path
from . import views


urlpatterns = [
    path('', views.recipes),
    path('update_recipe/<id>', views.update_recipe, name='update_recipe'),
    path('update_recipes/<id>', views.delete_recipe, name='delete_recipe')
]

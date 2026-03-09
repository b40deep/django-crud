from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('todos/', views.todos, name='todos'),
    path('add-todo/', views.add_todo, name='add-todo'),
    path('create-todo/', views.create_todo, name='create-todo'),
]

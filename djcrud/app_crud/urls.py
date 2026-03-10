from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('todos/', views.todos, name='todos'),
    path('add-todo/', views.add_todo, name='add-todo'),
    path('create-todo/', views.create_todo, name='create-todo'),
    path('edit-todo/<str:pk>/', views.edit_todo, name='edit-todo'),
    path('update-todo/<int:pk>/', views.update_todo, name='update-todo'),
    path('delete-todo/<int:pk>/', views.delete_todo, name='delete-todo'),
]

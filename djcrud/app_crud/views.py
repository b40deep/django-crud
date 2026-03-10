from django.http import HttpResponseRedirect
from django.shortcuts import redirect, render, HttpResponse
from django.urls import reverse
from .models import TodoItem

# Create your views here.

def home(request):
    # return HttpResponse("Mugyebaleko, Ensi!")
    return render(request, "home.html")

def todos(request):
    items = TodoItem.objects.all()
    return render(request, "todos.html", {"todos":items})

def add_todo(request):
    return render(request, "add-todo.html")
    # return HttpResponse('adding the todo goes here')
    
def create_todo(request):
    if request.method == 'POST':
        todo_title = request.POST.get('title')
        todo_status = request.POST.get('completed')
        if todo_title:
            TodoItem.objects.create(title=todo_title, completed=todo_status=='on')
            return redirect('todos')

def edit_todo(request,pk):
    context = {'todo': TodoItem.objects.get(id=pk)}
    print(context)
    return render(request, "edit-todo.html", context)

def update_todo(request, pk):
    if request.method == 'POST':
        todo_title = request.POST.get('title')
        todo_status = request.POST.get('completed')
        if todo_title:
            todo = TodoItem.objects.get(id=pk)
            todo.title=todo_title
            todo.completed=todo_status=='on'
            todo.save()
            return redirect('todos')
    # return HttpResponse('deleting the todo goes here')

def delete_todo(request, pk):
    if request.method == 'GET':
        todo = TodoItem.objects.get(id=pk)
        print(f'testing___{todo}')
        todo.delete()
        return redirect('todos')
    
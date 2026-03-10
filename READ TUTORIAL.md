### setting up a new app in your django project
```
python manage.py startapp app_name
```
then register it in the main project `settings.py`
```python
INSTALLED_APPS = [
    'app_name'
]
```
then register its urls in the main project `urls.py`
```python
from django.urls import path, include #added include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('app_name.urls')), #added app_name urls file
]
```

### running the django webserver to view your work
```
python manage.py runserver
```

### setting up the django admin panel
```
python manage.py createsuperuser
```
<br/>
<br/>
<br/>

# DB to store
### create your DB `model` inside your `app`'s `models.py` 
``` python
class TodoItem(models.Model):
    title = models.CharField(max_length=200)
    completed = models.BooleanField(default=False)
```

### register your DB `model` inside your `app`'s `admin.py` so it can be seen by admin panel.
``` python
from .models import TodoItem

# Register your models here.
admin.site.register(TodoItem)
```

### make migrations to update the actual SQLite DB
```
python manage.py makemigrations
python manage.py migrate 
```

<br/>
<br/>
<br/>

# Template to display
### create an html `template` to view your DB items
- create it inside `your_app/templates/`
- give it a name e.g., `your_app/templates/todos.html`
- borrow styling from base template if you have it
- then add code to display your DB items
``` html
{% extends "base.html" %}
{% block content  %}

<h1>Todo List</h1>
<ul>
    {% for todo in todos %}
        <li>
            {{ todo.title}} : {% if todo.completed %}Completed{%else%}Not Completed{% endif %}
        </li>
    {% endfor %}
</ul>
{% endblock  %}
```


<br/>
<br/>
<br/>

# View to control
### create a `view` inside your `app` to render the `template`
- since we're using a `dict` in the html template above `{% for todo in todos %}`
- we should pass a `dict` to the html template `{"todos":items}`

``` python
from .models import TodoItem

def todos(request):
    items = TodoItem.objects.all()
    return render(request, "todos.html", {"todos":items})
```

### then create a `url` for this `template` / `route`
``` python
urlpatterns = [
    path('', views.home, name='home'),
    path('todos/', views.todos, name='todos'), # url we've added
]
```

### 
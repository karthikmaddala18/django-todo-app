from django.shortcuts import render, get_object_or_404
from .models import TodoList

def all_lists(request):
    lists = TodoList.objects.all()
    return render(request, "taskapp/lists.html", {"lists": lists})


def edit_list(request, list_id):
    todo_list = get_object_or_404(TodoList, id=list_id)
    return render(request, "taskapp/task_list.html", {
        "todo_list": todo_list
    })

from django.shortcuts import redirect

def add_task(request, list_id):
    if request.method == "POST":
        todo_list = get_object_or_404(TodoList, id=list_id)
        title = request.POST.get("title")

        if title:
            todo_list.tasks.create(title=title)

        return redirect('edit_list', list_id=list_id)

def delete_list(request, list_id):
    todo_list = get_object_or_404(TodoList, id=list_id)
    todo_list.delete()
    return redirect('all_lists')

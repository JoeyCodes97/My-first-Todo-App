from django.shortcuts import redirect, render
from . models import Task
from . forms import TaskForm

# Create and list tasks
def task_list(request):

    # Query all of the tasks
    task = Task.objects.all()

    # Start with emplty form, asign it to form. A blank form with empty spapces.
    form = TaskForm()

    # If user clicked submit and the form is filled out
    if request.method == "POST":

        # Form when someone has already written into it. Basically everything the user has typed.
        form = TaskForm(request.POST)

        # If the form is valid...
        if form.is_valid():
            
            # Save it
            form.save()

            # Redirect is to send the user to a different URL
            return redirect('tasks:task_list')

    # Box with two compartments:
    context = {'tasks':task, 'forms': form}

    # "Now the task is saved, tell browser to go to a different page — specifically, the task list page."
    # Render is for TEMPLATE
    return render(request,'tasks/task_list.html', context)


# Update Task

# WHAT: Pre-fills the form with an existing task's data (GET) OR saves edits (POST)
# URL:  /tasks/update/1/  (or any task ID)
def update_task(request, pk):

    # pk = the task's ID number, grabbed from the URL
    # Go into the database and find the ONE task we want to edit
    task = Task.objects.get(id=pk)

    # Create the form, but stuff it with that task's existing data
    # "instance=task" means "this form is editing an existing task, not creating a new one"
    form = TaskForm(instance=task)

    # Did the user click "save" after editing?
    if request.method == 'POST':

        # Recreate the form with TWO things:
        #   1. Whatever the user typed/edited (request.POST)
        #   2. The original task as the base (instance=task)
        form = TaskForm(request.POST, instance=task)

        # Check that the data is valid (title isn't blank, etc.)
        if form.is_valid():

            # Save the changes to the database (UPDATES the existing row, doesn't add a new one)
            form.save()

            # Send the user back to the task list page so they can see the edited task
            return redirect('tasks:task_list')

    # This runs on GET (first time arriving) OR when the form has errors (invalid POST)
    # Give the template BOTH the pre-filled form AND all tasks (for the loop)
    context = {'task': task, 'forms': form}

    # Reuse the same template as the list page — it has the form and the task loop
    return render(request, 'tasks/task_list.html', context)



def delete_task(request, pk):
    task = Task.objects.get(id=pk)
    
    if request.method == 'POST':
        task.delete()
        return redirect('tasks:task_list')
    
    context = {'task': task}
    return render(request, 'tasks/delete_task.html', context)


def toggle_completed(request, pk):
    task = Task.objects.get(id=pk)
    task.completed = not task.completed
    task.save()
    return redirect('tasks:task_list')






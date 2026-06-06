from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.models import User
from .models import Task
from .forms import TaskForm

from django.contrib.auth.models import User

def register(request):
    if request.method == "POST":

        fullname = request.POST["fullname"]
        email = request.POST["email"]
        password = request.POST["password"]
        confirm_password = request.POST["confirm_password"]

        if password == confirm_password:

            User.objects.create_user(
                username=email,
                first_name=fullname,
                email=email,
                password=password
            )

            return redirect('/')

    return render(request,'register.html')

def user_login(request):

    if request.method == "POST":

        email = request.POST["email"]
        password = request.POST["password"]

        user = authenticate(
            request,
            username=email,
            password=password
        )

        if user:
            login(request,user)
            return redirect('/dashboard/')

    return render(request,'login.html')

def dashboard(request):

    if not request.user.is_authenticated:
        return redirect('/')

    if request.method == "POST":

        form = TaskForm(request.POST)

        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()

    tasks = Task.objects.filter(user=request.user)

    return render(
        request,
        'dashboard.html',
        {
            'tasks':tasks,
            'form':TaskForm()
        }
    )


def delete_task(request,id):

    task = get_object_or_404(Task,id=id)
    task.delete()

    return redirect('/dashboard/')


def logout_user(request):
    logout(request)
    return redirect('/') 
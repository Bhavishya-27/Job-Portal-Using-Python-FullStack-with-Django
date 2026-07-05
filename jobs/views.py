from django.shortcuts import render
from .models import Job

from django.db.models import Q

def home(request):
    query = request.GET.get('q')

    if query:
        jobs = Job.objects.filter(
            Q(title__icontains=query) |
            Q(company__icontains=query) |
            Q(location__icontains=query)
        )
    else:
        jobs = Job.objects.all()

    return render(request, 'home.html', {'jobs': jobs})

from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .forms import RegisterForm

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            return redirect('login')
    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})

from django.contrib.auth import authenticate, login

def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:
            login(request, user)
            return redirect('home')

    return render(request, 'login.html')
from django.contrib.auth import logout

def user_logout(request):
    logout(request)
    return redirect('login')
from .forms import JobForm

def add_job(request):
    if request.method == 'POST':
        form = JobForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = JobForm()

    return render(request, 'add_job.html', {'form': form})
from .models import Job, Application
from django.contrib.auth.decorators import login_required

@login_required
def apply_job(request, job_id):
    job = Job.objects.get(id=job_id)

    Application.objects.create(
        user=request.user,
        job=job
    )

    return redirect('home')
@login_required
def my_applications(request):
    applications = Application.objects.filter(
        user=request.user
    )

    return render(
        request,
        'my_applications.html',
        {'applications': applications}
    )
from .forms import ResumeForm

@login_required
def upload_resume(request):

    if request.method == 'POST':
        form = ResumeForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            resume = form.save(commit=False)
            resume.user = request.user
            resume.save()

            return redirect('home')

    else:
        form = ResumeForm()

    return render(
        request,
        'upload_resume.html',
        {'form': form}
    )

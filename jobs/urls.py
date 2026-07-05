from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('add-job/', views.add_job, name='add_job'),
path('apply/<int:job_id>/', views.apply_job, name='apply_job'),

path(
    'my-applications/',
    views.my_applications,
    name='my_applications'
),
path(
    'upload-resume/',
    views.upload_resume,
    name='upload_resume'
),
path('logout/', views.user_logout, name='logout'),
]

from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),
    #athelete
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    #coach
    path('coach/register/', views.coach_register, name='coach_register'),
    path('coach/dashboard/', views.coach_dashboard, name='coach_dashboard'),
    path('logout/', views.user_logout, name='logout'),
    path('add-performance/', views.add_performance, name='add_performance'),
    path('coach/add-performance/',views.coach_add_performance,name='coach_add_performance'),
    path('pending-performances/', views.pending_performances, name='pending_performances'),
    path('approve-performance/<int:performance_id>/', views.approve_performance, name='approve_performance'),
    path('reject-performance/<int:performance_id>/', views.reject_performance, name='reject_performance'),
] 

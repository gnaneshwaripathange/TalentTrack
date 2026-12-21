
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout

from .forms import (
    AthleteRegistrationForm, 
    CoachRegistrationForm,
    CricketPerformanceForm,
    CoachPerformanceForm
)
from .models import Athlete, Coach,CricketPerformance


def home(request):
    return render(request, 'athletes/home.html')


def register(request):
    if request.method == 'POST':
        form = AthleteRegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = AthleteRegistrationForm()

    return render(request, 'athletes/register.html', {
        'form': form
    })


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)

            if hasattr(user, 'athlete'):
                return redirect('dashboard')

            elif hasattr(user, 'coach'):
                return redirect('coach_dashboard')

            logout(request)
            return render(request, 'athletes/login.html', {
                'error': 'No athlete or coach profile found.'
            })

        return render(request, 'athletes/login.html', {
            'error': 'Invalid username or password'
        })

    return render(request, 'athletes/login.html')



@login_required
def dashboard(request):
    try:
        athlete = Athlete.objects.get(user=request.user)
    except Athlete.DoesNotExist:
        return redirect('coach_dashboard')

    performances = CricketPerformance.objects.filter(
        athlete=athlete
    ).order_by('-match_date')
    approved_performances = performances.filter(status='APPROVED')

    return render(request, 'athletes/dashboard.html', {
        'athlete': athlete,
        'performances': performances,
        'approved_performances': approved_performances
    })



@login_required
def coach_dashboard(request):
    try:
        coach = Coach.objects.get(user=request.user)
    except Coach.DoesNotExist:
        return redirect('dashboard')

    athletes = Athlete.objects.all().prefetch_related('performances')

    return render(request, 'athletes/coach_dashboard.html', {
        'coach': coach,
        'athletes': athletes
    })


@login_required
def pending_performances(request):

    try:
        coach = Coach.objects.get(user=request.user)
    except Coach.DoesNotExist:
        return redirect('dashboard')

    performances = CricketPerformance.objects.filter(
        status='PENDING'
    ).select_related('athlete').order_by('-match_date')

    return render(request, 'athletes/pending_performances.html', {
        'coach': coach,
        'performances': performances
    })


@login_required
def approve_performance(request, performance_id):

    if request.method != 'POST':
        return redirect('pending_performances')

    try:
        Coach.objects.get(user=request.user)
    except Coach.DoesNotExist:
        return redirect('dashboard')

    performance = CricketPerformance.objects.get(
        id=performance_id,
        status='PENDING'
    )

    performance.status = 'APPROVED'
    performance.save()

    return redirect('pending_performances')


@login_required
def reject_performance(request, performance_id):

    if request.method != 'POST':
        return redirect('pending_performances')

    try:
        Coach.objects.get(user=request.user)
    except Coach.DoesNotExist:
        return redirect('dashboard')

    performance = CricketPerformance.objects.get(
        id=performance_id,
        status='PENDING'
    )

    performance.status = 'REJECTED'
    performance.save()

    return redirect('pending_performances')





def coach_register(request):
    if request.method == 'POST':
        form = CoachRegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = CoachRegistrationForm()

    return render(request, 'athletes/coach_register.html', {
        'form': form
    })

def user_logout(request):
    logout(request)
    return redirect('home')



# Coach adds performance for a selected athlete

@login_required
def coach_add_performance(request):

    try:
        coach = Coach.objects.get(user=request.user)
    except Coach.DoesNotExist:
        return redirect('dashboard')

    if request.method == 'POST':
        form = CoachPerformanceForm(request.POST)

        if form.is_valid():
            performance = form.save(commit=False)
            performance.status = 'APPROVED'
            performance.save()

            return redirect('coach_dashboard')

    else:
        form = CoachPerformanceForm()

    return render(request, 'athletes/add_performance.html', {
        'form': form
    })


# Athlete adds their own performance

@login_required
def add_performance(request):

    try:
        athlete = Athlete.objects.get(user=request.user)
    except Athlete.DoesNotExist:
        return redirect('coach_dashboard')

    if request.method == 'POST':
        form = CricketPerformanceForm(request.POST)

        if form.is_valid():
            performance = form.save(commit=False)
            performance.athlete = athlete
            performance.status = 'PENDING'
            performance.save()

            return redirect('dashboard')

    else:
        form = CricketPerformanceForm()

    return render(request, 'athletes/add_performance.html', {
        'form': form
    })

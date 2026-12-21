
from django import forms
from django.contrib.auth.models import User
from .models import Athlete,Coach, CricketPerformance


class AthleteRegistrationForm(forms.ModelForm):

    username = forms.CharField(max_length=150)
    email = forms.EmailField()
    password = forms.CharField(
        widget=forms.PasswordInput
    )

    class Meta:
        model = Athlete
        fields = [
            'full_name',
            'age',
            'location',
            'role',
            'batting_style',
            'bowling_style',
            'experience'
        ]

    def save(self, commit=True):
        athlete = super().save(commit=False)

        user = User.objects.create_user(
            username=self.cleaned_data['username'],
            email=self.cleaned_data['email'],
            password=self.cleaned_data['password']
        )

        athlete.user = user

        if commit:
            athlete.save()

        return athlete


class CoachRegistrationForm(forms.ModelForm):

    username = forms.CharField(max_length=150)
    email = forms.EmailField()
    password = forms.CharField(
        widget=forms.PasswordInput
    )

    class Meta:
        model = Coach
        fields = [
            'full_name',
            'location',
            'specialization',
            'experience'
        ]

    def clean_username(self):
        username = self.cleaned_data['username']

        if User.objects.filter(username=username).exists():
            raise forms.ValidationError(
                "Username already exists. Choose another."
            )

        return username

    def clean_email(self):
        email = self.cleaned_data['email']

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "Email already registered. Use another."
            )

        return email

    def save(self, commit=True):
        coach = super().save(commit=False)

        user = User.objects.create_user(
            username=self.cleaned_data['username'],
            email=self.cleaned_data['email'],
            password=self.cleaned_data['password']
        )

        coach.user = user

        if commit:
            coach.save()

        return coach



class CoachPerformanceForm(forms.ModelForm):

    class Meta:
        model = CricketPerformance

        fields = [
            'athlete',
            'matches_played',
            'runs_scored',
            'wickets_taken',
            'batting_average',
            'strike_rate',
            'bowling_economy',
            'match_date'
        ]

        widgets = {
            'match_date': forms.DateInput(
                attrs={'type': 'date'}
            )
        }

class CricketPerformanceForm(forms.ModelForm):

    class Meta:
        model = CricketPerformance

        fields = [
            'matches_played',
            'runs_scored',
            'wickets_taken',
            'batting_average',
            'strike_rate',
            'bowling_economy',
            'match_date'
        ]

        widgets = {
            'match_date': forms.DateInput(
                attrs={'type': 'date'}
            )
        }

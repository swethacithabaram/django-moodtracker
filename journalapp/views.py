from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model, authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_protect
from .models import MoodEntry
from datetime import date 
import random
from datetime import date
from django.db.models import Count
import calendar
from collections import Counter
import json
from django.utils import timezone

from django.utils.safestring import mark_safe
User = get_user_model()


MOTIVATIONAL_QUOTES = [
    "You are stronger than you think 💪",
    "Take it one step at a time 🌿",
    "Even small progress is progress 🌈",
    "You got this 🔥",
    "Keep going, brighter days are ahead ☀️",
    "Your mood doesn’t define your worth 💖"
]




# ---------------- Register ----------------
def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        if not username or not email or not password1 or not password2:
            messages.error(request, "All fields are required")
            return redirect('journalapp:form_register')

        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect('journalapp:form_register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('journalapp:form_register')

        User.objects.create_user(username=username, email=email, password=password1)
        messages.success(request, "Registered successfully")
        return redirect('journalapp:form_login')

    return render(request, 'register.html')


# ---------------- Login ----------------
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            return redirect('journalapp:today_entry')
        else:
            messages.error(request, "Invalid credentials")
    return render(request, 'login.html')


# ---------------- Logout ----------------
@login_required

def user_logout(request):
    logout(request)
    return redirect('jounallapp:form_login')


# ---------------- Today's Mood Entry ----------------
@login_required
@csrf_protect
def today_view(request):
    if request.method == "POST":
        mood = request.POST.get("mood")
        notes = request.POST.get("notes", "")
        MoodEntry.objects.update_or_create(
            user=request.user,
             date=date.today(), 
            defaults={"mood": mood, "notes": notes}
        )
        messages.success(request, "Today's mood saved!")
        return redirect('journalapp:dashboard')

    return render(request,'today.html')


# ---------------- Dashboard ----------------

# @login_required

# def dashboard(request):
#     entries = MoodEntry.objects.filter(user=request.user).order_by("-date")
#     latest_entry = entries.first()
#     quote = random.choice(MOTIVATIONAL_QUOTES)
#     return render(request, "dashboard.html", {
#         "user": request.user,
#         "latest_entry": latest_entry,
#         "quote": quote,
#         "entries": entries,
#     })





@login_required
def dashboard(request):
    user_entries = MoodEntry.objects.filter(user=request.user).order_by('-date')

    # latest entry
    latest_entry = user_entries.first()

    # random quote
    quote = random.choice(MOTIVATIONAL_QUOTES)

    # calendar (this month all entries)
    today = date.today()
    month_entries = user_entries.filter(date__year=today.year, date__month=today.month)

    calendar_entries = [
        {"title": entry.mood, "start": entry.date.isoformat()}
        for entry in month_entries
    ]

    # chart data
    mood_counts = Counter([entry.mood for entry in month_entries])
    chart_labels = list(mood_counts.keys())
    chart_values = list(mood_counts.values())

    return render(request, "dashboard.html", {
        "latest_entry": latest_entry,
        "quote": quote,
        "entries": user_entries,
        "calendar_json": mark_safe(json.dumps(calendar_entries)),
        "chart_labels": mark_safe(json.dumps(chart_labels)),
        "chart_values": mark_safe(json.dumps(chart_values)),
    })















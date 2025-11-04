# from django.db import models
# from django.contrib.auth.models import AbstractUser
# from django.conf import settings

# class CustomUser(AbstractUser):
#     pass

# class MoodEntry(models.Model):
#     user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
#     mood = models.CharField(max_length=20)
#     notes = models.TextField(blank=True, null=True)
#     date = models.DateField(auto_now_add=True)



from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings

class CustomUser(AbstractUser):
    pass


class MoodEntry(models.Model):
    MOOD_CHOICES = [
        ("😊", "Happy"),
        ("😢", "Sad"),
        ("😡", "Angry"),
        ("😴", "Tired"),
        ("🤩", "Excited"),
        ("😐", "Neutral"),
        ("😇", "Grateful"),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    mood = models.CharField(max_length=10, choices=MOOD_CHOICES)
    notes = models.TextField(blank=True, null=True)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.mood} on {self.date.strftime('%Y-%m-%d')}"







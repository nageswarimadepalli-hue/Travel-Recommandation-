from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    home_country = models.CharField(max_length=100, default="India")
    home_city = models.CharField(max_length=100, default="Visakhapatnam")
    preferred_currency = models.CharField(max_length=10, default="USD")
    preferred_travel_style = models.CharField(max_length=50, default="Balanced")
    travel_interests = models.JSONField(default=list, help_text="List of interests e.g. ['Culture', 'Beaches']")
    bio = models.TextField(blank=True, default="Passionate global traveler.")
    avatar_url = models.URLField(max_length=500, blank=True, null=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"


@receiver(post_save, sender=User)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)
    else:
        if hasattr(instance, 'profile'):
            instance.profile.save()

from django.db import models
from django.contrib.auth import get_user_model



class UserProfile(models.Model):
    """Extra profile data for studyai users (linked to Django auth User)."""

    user = models.OneToOneField(get_user_model(), on_delete=models.CASCADE, related_name="profile")
    name = models.CharField(max_length=255)
    city = models.CharField(max_length=255, blank=True, default="")
    registration_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=["user"]),
        ]

    def __str__(self) -> str:
        return f"{self.name} ({self.user.email})"



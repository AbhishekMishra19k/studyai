from django.db import models
from django.conf import settings


class TestHistory(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="test_histories",
    )
    subject = models.CharField(max_length=255)
    topic = models.CharField(max_length=255)
    total_questions = models.PositiveIntegerField()
    correct_answers = models.PositiveIntegerField()
    date = models.DateField()
    time = models.TimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=["user", "subject", "topic"]),
            models.Index(fields=["user", "date"]),
        ]
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.user} - {self.subject}/{self.topic} ({self.date})"


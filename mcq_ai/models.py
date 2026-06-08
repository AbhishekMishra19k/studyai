from django.conf import settings
from django.db import models


class TestHistory(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="test_histories")
    subject = models.CharField(max_length=255)
    topic = models.CharField(max_length=255)
    total_questions = models.PositiveIntegerField()
    correct_answers = models.PositiveIntegerField()
    marks_per_question = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=["user", "subject", "topic"]),
            models.Index(fields=["user", "created_at"]),
        ]
        ordering = ["-created_at"]

    @property
    def percentage(self) -> int:
        if self.total_questions <= 0:
            return 0
        return int((self.correct_answers / self.total_questions) * 100)

    def __str__(self) -> str:
        return f"{self.user} - {self.subject}/{self.topic} ({self.percentage}%)"


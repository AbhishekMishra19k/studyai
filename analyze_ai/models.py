from django.conf import settings
from django.db import models


class TopicProgress(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="topic_progress")
    subject = models.CharField(max_length=255)
    topic = models.CharField(max_length=255)
    total_attempts = models.PositiveIntegerField(default=0)
    total_correct = models.PositiveIntegerField(default=0)
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=["user", "subject", "topic"]),
        ]
        unique_together = ("user", "subject", "topic")

    @property
    def percentage(self) -> int:
        if self.total_attempts <= 0:
            return 0
        return int((self.total_correct / self.total_attempts) * 100)

    def __str__(self) -> str:
        return f"{self.user_id}: {self.subject}/{self.topic} ({self.percentage}%)"


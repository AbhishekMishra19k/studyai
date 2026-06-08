from django.db import models
from django.contrib.auth import get_user_model


User = get_user_model()


class TopicProgress(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    topic = models.CharField(max_length=255)
    total_attempts = models.IntegerField(default=0)
    total_correct = models.IntegerField(default=0)
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=["user", "subject", "topic"]),
        ]

    @property
    def percentage(self):
        if self.total_attempts > 0:
            return round((self.total_correct / self.total_attempts) * 100, 2)
        return 0


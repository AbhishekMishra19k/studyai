from django.db import models
from django.conf import settings


class TopicProgress(models.Model):


    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="topic_progress",
    )
    subject = models.CharField(max_length=255)
    topic = models.CharField(max_length=255)
    percentage_score = models.PositiveSmallIntegerField(help_text="0-100")
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["user", "subject", "topic"], name="unique_user_subject_topic_progress"),
        ]
        indexes = [
            models.Index(fields=["user", "subject"]),
            models.Index(fields=["user", "subject", "topic"]),
        ]
        ordering = ["-last_updated"]

    def __str__(self) -> str:
        return f"{self.user} - {self.subject}/{self.topic}: {self.percentage_score}%"


class HelpingAIChat(models.Model):
    SUBJECT_CHOICES = [
        ("Maths", "Maths"),
        ("Physics", "Physics"),
        ("Chemistry", "Chemistry"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="helping_ai_chats",
    )
    subject = models.CharField(max_length=20, choices=SUBJECT_CHOICES)
    question = models.TextField()
    answer = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=["user", "subject", "created_at"]),
        ]
        ordering = ["created_at"]

    def __str__(self) -> str:
        return f"{self.user} - {self.subject} - {self.question[:40]}"


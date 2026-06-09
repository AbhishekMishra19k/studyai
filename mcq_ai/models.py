from django.db import models

from django.conf import settings
from django.contrib.auth import get_user_model


User = get_user_model()


class TestHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    topic = models.CharField(max_length=255)
    total_questions = models.IntegerField()
    correct_answers = models.IntegerField()
    marks_per_question = models.IntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def percentage(self):
        if self.total_questions > 0:
            return round((self.correct_answers / self.total_questions) * 100, 2)
        return 0


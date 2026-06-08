from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from accounts.models import UserProfile
from mcq_ai.models import TestHistory

from .models import TopicProgress


@login_required
def dashboard_view(request):
    history = TestHistory.objects.filter(user=request.user).order_by("-created_at")
    topic_progress = TopicProgress.objects.filter(user=request.user)

    profile = UserProfile.objects.filter(user=request.user).first()
    city = profile.city if profile else ""

    city_progress_qs = TopicProgress.objects.filter(user__profile__city=city) if city else TopicProgress.objects.none()

    leaderboard = []
    if city:
        users_in_city = UserProfile.objects.filter(city=city).values_list("user_id", flat=True)
        for uid in users_in_city:
            total_attempts = TopicProgress.objects.filter(user_id=uid).aggregate(total=models.Sum("total_attempts")).get("total") or 0
            total_correct = TopicProgress.objects.filter(user_id=uid).aggregate(total=models.Sum("total_correct")).get("total") or 0
            score = round((total_correct / total_attempts) * 100, 2) if total_attempts > 0 else 0
            leaderboard.append({"user_id": uid, "username": str(uid), "score": score})

        leaderboard.sort(key=lambda x: x["score"], reverse=True)
        leaderboard = leaderboard[:10]

    context = {
        "history": history,
        "topic_progress": topic_progress,
        "leaderboard": leaderboard,
        "city": city,
    }
    return render(request, "analyze_ai/dashboard.html", context)


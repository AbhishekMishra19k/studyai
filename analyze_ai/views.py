from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.shortcuts import render

from accounts.models import UserProfile
from mcq_ai.models import TestHistory

from .models import TopicProgress


@login_required
def dashboard_view(request):
    history = TestHistory.objects.filter(user=request.user).order_by('-created_at')
    topic_progress = TopicProgress.objects.filter(user=request.user)

    profile = UserProfile.objects.filter(user=request.user).first()
    city = profile.city if profile else ''

    leaderboard = []
    if city:
        users_in_city = UserProfile.objects.filter(city=city).select_related('user')
        for up in users_in_city:
            total_attempts = (
                TopicProgress.objects.filter(user_id=up.user_id).aggregate(total=Sum('total_attempts')).get('total')
                or 0
            )
            total_correct = (
                TopicProgress.objects.filter(user_id=up.user_id).aggregate(total=Sum('total_correct')).get('total')
                or 0
            )
            score = round((total_correct / total_attempts) * 100, 2) if total_attempts > 0 else 0
            leaderboard.append({"user_id": up.user_id, "username": up.user.username, "score": score})

        leaderboard.sort(key=lambda x: x['score'], reverse=True)
        leaderboard = leaderboard[:10]

    context = {
        'history': history,
        'topic_progress': topic_progress,
        'leaderboard': leaderboard,
        'city': city,
    }
    return render(request, 'analyze_ai/dashboard.html', context)


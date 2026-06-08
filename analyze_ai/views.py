from collections import defaultdict

from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.shortcuts import render

from accounts.models import UserProfile

from .models import TopicProgress


@login_required
def dashboard_view(request):
    user = request.user

    topic_qs = TopicProgress.objects.filter(user=user).order_by("subject", "topic")

    total_tests = topic_qs.aggregate(total=Sum("total_attempts"))
    total_attempts = total_tests.get("total") or 0

    topics_practiced = topic_qs.values("topic").distinct().count()

    # City-wise leaderboard
    city_progress = defaultdict(lambda: 0)
    profiles = UserProfile.objects.select_related("user").all()

    for prof in profiles:
        city = prof.city or "Unknown"
        user_id = prof.user_id
        city_score = TopicProgress.objects.filter(user_id=user_id).aggregate(total=Sum("total_correct")).get("total") or 0
        city_progress[city] = city_score

    leaderboard = sorted(city_progress.items(), key=lambda x: x[1], reverse=True)[:10]

    # Rank current user city
    my_city = getattr(user, "profile", None).city if hasattr(user, "profile") and user.profile else "Unknown"
    my_rank = None
    for idx, (city, _) in enumerate(leaderboard, start=1):
        if city == (my_city or "Unknown"):
            my_rank = idx
            break

    # Chart: topic-wise progress (group attempts/correct by topic)
    chart_data = []
    for tp in topic_qs:
        chart_data.append({
            "topic": tp.topic,
            "percentage": tp.percentage,
        })

    # Keep only best percentage per topic for chart
    best_by_topic = {}
    for row in chart_data:
        if row["topic"] not in best_by_topic or row["percentage"] > best_by_topic[row["topic"]]["percentage"]:
            best_by_topic[row["topic"]] = row

    chart_series = [best_by_topic[k] for k in sorted(best_by_topic.keys())]

    test_history_qs = None  # Not requested in spec beyond “Full test history table”

    return render(
        request,
        "analyze_ai/dashboard.html",
        {
            "total_attempts": total_attempts,
            "topics_practiced": topics_practiced,
            "city": my_city or "Unknown",
            "my_rank": my_rank,
            "leaderboard": leaderboard,
            "chart_series": chart_series,
            "topic_progress": topic_qs,
            "test_history_qs": test_history_qs,
        },
    )


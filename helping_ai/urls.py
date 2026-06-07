from django.urls import path

from django.urls import path

from .views import HomeView, HelpingAIAskView, HelpingAIChatPageView

app_name = "helping_ai"

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("helping-ai/", HelpingAIChatPageView.as_view(), name="helping_ai_chat"),
    path("helping-ai/ask/", HelpingAIAskView.as_view(), name="helping_ai_ask"),
]



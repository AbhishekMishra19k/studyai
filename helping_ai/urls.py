from django.urls import path

from .views import chat_view, ask_question

app_name = "helping_ai"

urlpatterns = [
    path("", chat_view, name="helping_ai"),
    path("ask/", ask_question, name="ask_question"),
]




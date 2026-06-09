from django.urls import path

from .views import ask_question, chat_view

urlpatterns = [
    path('', chat_view, name='helping_ai'),
    path('ask/', ask_question, name='ask_question'),
]


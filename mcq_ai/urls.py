from django.urls import path

from .views import generate_mcq, save_result, upload_view

app_name = "mcq_ai"

urlpatterns = [
    path("", upload_view, name="mcq_ai"),
    path("generate/", generate_mcq, name="generate_mcq"),
    path("save-result/", save_result, name="save_result"),
]


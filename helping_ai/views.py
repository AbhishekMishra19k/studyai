import json

from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

import google.generativeai as genai


SUBJECTS = [
    "Mathematics",
    "Physics",
    "Chemistry",
    "Biology",
    "General Science",
]


def _configure_genai():
    api_key = getattr(settings, "GEMINI_API_KEY", "")
    if not api_key:
        raise ValueError("GEMINI_API_KEY is not configured")
    genai.configure(api_key=api_key)


@login_required
def chat_view(request):
    subject = (request.GET.get("subject") or "General Science").strip()
    if subject not in SUBJECTS:
        subject = "General Science"

    return render(
        request,
        "helping_ai/chat.html",
        {
            "subjects": SUBJECTS,
            "active_subject": subject,
        },
    )


@require_POST
@login_required
def ask_question(request):
    try:
        try:
            data = json.loads(request.body.decode("utf-8")) if request.body else {}
        except json.JSONDecodeError:
            data = {}

        question = (data.get("question") or "").strip()
        subject = (data.get("subject") or "General Science").strip()

        if not question:
            return JsonResponse({"success": False, "error": "Question is required"}, status=400)

        if subject not in SUBJECTS:
            subject = "General Science"

        _configure_genai()

        model = genai.GenerativeModel("gemini-1.5-flash")
        prompt = (
            f"You are a helpful study assistant. "
            f"Subject: {subject}. "
            f"Question: {question}. "
            "Give clear step-by-step explanation for a student."
        )

        response = model.generate_content(prompt)
        return JsonResponse({"success": True, "answer": (response.text or "").strip()})

    except Exception as e:
        return JsonResponse({"success": False, "error": str(e)}, status=500)


import json
import os

from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from .models import HelpingAIChat


SUBJECTS = ["Mathematics", "Physics", "Chemistry", "Biology"]


@login_required
def chat_view(request):
    subject = (request.GET.get("subject") or "Mathematics").strip()
    if subject not in SUBJECTS:
        subject = "Mathematics"

    chats = HelpingAIChat.objects.filter(user=request.user, subject=subject).order_by("created_at")
    return render(
        request,
        "helping_ai/chat.html",
        {
            "subjects": SUBJECTS,
            "active_subject": subject,
            "chats": chats,
        },
    )


@require_POST
@login_required
def ask_question(request):
    try:
        try:
            payload = json.loads(request.body.decode("utf-8")) if request.body else {}
        except json.JSONDecodeError:
            payload = {}

        subject = (payload.get("subject") or "").strip()
        question = (payload.get("question") or "").strip()

        if subject not in SUBJECTS:
            return JsonResponse({"error": "Invalid subject."}, status=400)
        if not question:
            return JsonResponse({"error": "Question is required."}, status=400)

        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            return JsonResponse({"error": "GEMINI_API_KEY is not configured."}, status=500)

        from google import genai
        from google.genai import types

        client = genai.Client(api_key=api_key)

        prompt = (
            f"Subject: {subject}\n\n"
            f"Question: {question}\n\n"
            "Answer with a clear, step-by-step explanation."
        )

        resp = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=[types.Content(role="user", parts=[types.Part(text=prompt)])],
            config=types.GenerateContentConfig(temperature=0.2, max_output_tokens=900),
        )

        answer = resp.text.strip() if getattr(resp, "text", None) else str(resp).strip()

        HelpingAIChat.objects.create(user=request.user, subject=subject, question=question, answer=answer)
        return JsonResponse({"answer": answer})

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)


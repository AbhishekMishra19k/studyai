import json
import os
from datetime import date

from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from analyze_ai.models import TopicProgress

from .models import TestHistory


@login_required
def upload_view(request):
    return render(request, "mcq_ai/quiz.html")


@require_POST
@login_required
def generate_mcq(request):
    try:
        payload = json.loads(request.body.decode("utf-8")) if request.body else {}

        topic = (payload.get("topic") or "").strip()
        subject = (payload.get("subject") or "").strip()
        num_questions = int(payload.get("num_questions") or 10)
        marks_per_question = int(payload.get("marks_per_question") or 1)

        if not topic:
            return JsonResponse({"error": "topic is required"}, status=400)
        if not subject:
            subject = "Mathematics"

        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            return JsonResponse({"error": "GEMINI_API_KEY is not configured."}, status=500)

        from google import genai
        from google.genai import types

        prompt = (
            f"Generate {num_questions} MCQ questions on {topic} for {subject}. "
            "Return ONLY valid JSON array: "
            "[{'question':'...','options':{'A':'...','B':'...','C':'...','D':'...'},'correct':'A','explanation':'...'}]"
        )

        client = genai.Client(api_key=api_key)
        resp = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=[types.Content(role="user", parts=[types.Part(text=prompt)])],
            config=types.GenerateContentConfig(temperature=0.2, max_output_tokens=1800),
        )

        text = resp.text.strip() if getattr(resp, "text", None) else str(resp).strip()
        text = text.replace("```json", "").replace("```", "").strip()
        text = text.strip("` ")

        questions = json.loads(text)
        return JsonResponse({"questions": questions, "marks_per_question": marks_per_question})

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)


@require_POST
@login_required
def save_result(request):
    try:
        payload = json.loads(request.body.decode("utf-8")) if request.body else {}

        subject = (payload.get("subject") or "").strip() or "Mathematics"
        topic = (payload.get("topic") or "").strip()
        total_questions = int(payload.get("total_questions") or 0)
        correct_answers = int(payload.get("correct_answers") or 0)
        marks_per_question = int(payload.get("marks_per_question") or 1)

        if not topic:
            return JsonResponse({"error": "topic is required"}, status=400)

        history = TestHistory.objects.create(
            user=request.user,
            subject=subject,
            topic=topic,
            total_questions=total_questions,
            correct_answers=correct_answers,
            marks_per_question=marks_per_question,
        )

        tp, _ = TopicProgress.objects.get_or_create(user=request.user, subject=subject, topic=topic)
        tp.total_attempts = tp.total_attempts + total_questions
        tp.total_correct = tp.total_correct + correct_answers
        tp.save()

        return JsonResponse({"status": "ok", "history_id": history.id, "percentage": tp.percentage})

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)



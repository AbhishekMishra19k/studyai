import json
import os

from django.conf import settings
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
        subject = (payload.get("subject") or "").strip() or "Mathematics"
        num_questions = int(payload.get("num_questions") or 10)
        marks_per_question = int(payload.get("marks_per_question") or 1)

        if not topic:
            return JsonResponse({"success": False, "error": "topic is required"}, status=400)

        # Required by spec
        GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
        if not GEMINI_API_KEY:
            GEMINI_API_KEY = getattr(settings, 'GEMINI_API_KEY', '')

        if not GEMINI_API_KEY:
            return JsonResponse({"success": False, "error": "GEMINI_API_KEY is not configured."}, status=500)

        import google.generativeai as genai

        genai.configure(api_key=GEMINI_API_KEY)

        prompt = (
            f"Generate {num_questions} MCQs on '{topic}' for '{subject}'. "
            "Return ONLY valid JSON array, no markdown: "
            "[{'question':'...','options':{'A':'...','B':'...','C':'...','D':'...'},'correct':'A','explanation':'...'}]"
        )

        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(prompt)
        text = (response.text or "").strip()

        text = text.replace("```json", "").replace("```", "").strip()
        text = text.strip("` ").strip()

        questions = json.loads(text)
        return JsonResponse({"success": True, "questions": questions, "marks_per_question": marks_per_question})

    except Exception as e:
        return JsonResponse({"success": False, "error": str(e)}, status=500)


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
            return JsonResponse({"success": False, "error": "topic is required"}, status=400)

        TestHistory.objects.create(
            user=request.user,
            subject=subject,
            topic=topic,
            total_questions=total_questions,
            correct_answers=correct_answers,
            marks_per_question=marks_per_question,
        )

        # Required import rule by spec
        obj, _ = TopicProgress.objects.get_or_create(user=request.user, subject=subject, topic=topic)
        obj.total_attempts += total_questions
        obj.total_correct += correct_answers
        obj.save()

        return JsonResponse({"success": True})

    except Exception as e:
        return JsonResponse({"success": False, "error": str(e)}, status=500)


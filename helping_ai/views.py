from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from django.shortcuts import render
from django.views import View
from django.views.decorators.http import require_POST
from django.utils.decorators import method_decorator

from .models import HelpingAIChat


class HomeView(View):
    template_name = "helping_ai/home.html"

    def get(self, request):
        # Landing page should be visible to anonymous users as well.
        profile = getattr(request.user, "profile", None) if request.user.is_authenticated else None
        return render(request, self.template_name, {"profile": profile})


SUBJECTS = ["Maths", "Physics", "Chemistry"]


class HelpingAIChatPageView(LoginRequiredMixin, View):
    template_name = "helping_ai/helping_ai_chat.html"
    login_url = "accounts:login"

    def get(self, request):
        subject = request.GET.get("subject") or "Maths"
        if subject not in SUBJECTS:
            subject = "Maths"

        chats = HelpingAIChat.objects.filter(user=request.user, subject=subject).order_by("created_at")
        return render(
            request,
            self.template_name,
            {
                "subjects": SUBJECTS,
                "active_subject": subject,
                "chats": chats,
            },
        )


@method_decorator(require_POST, name="dispatch")
class HelpingAIAskView(LoginRequiredMixin, View):
    login_url = "accounts:login"

    def post(self, request):
        import os

        try:
            subject = request.POST.get("subject")
            question = (request.POST.get("question") or "").strip()

            if subject not in SUBJECTS:
                return JsonResponse({"error": "Invalid subject."}, status=400)
            if not question:
                return JsonResponse({"error": "Question is required."}, status=400)

            api_key = os.environ.get("GEMINI_API_KEY")
            if not api_key:
                return JsonResponse({"error": "GEMINI_API_KEY is not configured."}, status=500)

            # Gemini (Google Generative AI) client
            from google import genai
            from google.genai import types

            client = genai.Client(api_key=api_key)

            system_prompt = (
                "You are a helpful tutor AI for a student. "
                "Given a question in Maths, Physics, or Chemistry, "
                "answer with a clear, detailed step-by-step explanation. "
                "Use simple language and include relevant formulas when needed. "
                "Respond with numbered steps and short subheadings if appropriate."
            )

            prompt = (
                f"{system_prompt}\n\n"
                f"Subject: {subject}.\n\n"
                f"Question: {question}\n\n"
                "Provide the solution as step-by-step points."
            )

            resp = client.models.generate_content(
                model="gemini-1.5-flash",
                contents=[
                    types.Content(
                        role="user",
                        parts=[types.Part(text=prompt)],
                    )
                ],
                config=types.GenerateContentConfig(
                    temperature=0.2,
                    max_output_tokens=900,
                ),
            )

            answer = resp.text.strip() if getattr(resp, "text", None) else str(resp).strip()

            chat = HelpingAIChat.objects.create(
                user=request.user,
                subject=subject,
                question=question,
                answer=answer,
            )

            return JsonResponse({"answer": chat.answer})
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)


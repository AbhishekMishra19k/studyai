# TODO - StudyAI (Django)

- [ ] Step 1: Overwrite specified files (1-26) with complete, standalone code per the spec.
- [ ] Step 2: Ensure Gemini env loading via `GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')` in settings and API usage in AI views.
- [ ] Step 3: Enforce `login_required` on AI views.
- [ ] Step 4: Enforce CSRF header on all AJAX fetch calls in templates.
- [ ] Step 5: Fix import rules:
  - [ ] analyze_ai import: `from mcq_ai.models import TestHistory`
  - [ ] mcq_ai save_result import: `from analyze_ai.models import TopicProgress`
- [ ] Step 6: Ensure dark theme `#0f0f1a` everywhere in HTML.
- [ ] Step 7: Create/adjust `.gitignore` per spec.
- [ ] Step 8: Run migrations:
  - [ ] python manage.py makemigrations accounts
  - [ ] python manage.py makemigrations mcq_ai
  - [ ] python manage.py makemigrations analyze_ai
  - [ ] python manage.py migrate
- [ ] Step 9: Start dev server:
  - [ ] python manage.py runserver


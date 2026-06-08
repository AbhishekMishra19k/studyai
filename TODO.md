# TODO - StudyAI Tasks

- [x] Task 1: Create `.gitignore` with required entries.

- [x] Task 2: Replace `requirements.txt` with the specified dependency list.

- [x] Task 3: Replace `vercel.json` with the specified config.

- [x] Task 4: Replace `build_files.sh` with the specified script.

- [x] Task 5: Replace `studyai/settings.py` with the specified settings.



- [x] Task 6: Replace `studyai/urls.py` with the specified routes.


- [ ] Task 7: Replace `accounts/` files (models.py, forms.py, views.py, urls.py + create template files).
- [ ] [ ] Delete git-tracked `staticfiles/` artifacts (assumed already present) and add `staticfiles/` to `.gitignore`.
- [ ] Task 8: Replace `helping_ai/` files + standalone template `templates/helping_ai/chat.html`.
- [ ] Task 9: Replace `mcq_ai/` files + standalone template `templates/mcq_ai/quiz.html`.
- [ ] Task 10: Create full `analyze_ai/` app files (including models, views, urls) + dashboard template.
- [ ] Task 11: Create/replace `static/css/style.css` and `static/js/main.js`.
- [x] Task 12: Replace `templates/home.html` with standalone splash + navbar + sections + popup register.

- [ ] Ensure CSRF header usage in all AJAX fetch POST calls.
- [ ] Ensure mcq `save_result` updates `analyze_ai.TopicProgress`.
- [ ] Run migrations + server commands:
  - [ ] python manage.py makemigrations accounts
  - [ ] python manage.py makemigrations mcq_ai
  - [ ] python manage.py makemigrations analyze_ai
  - [ ] python manage.py migrate
  - [ ] python manage.py runserver


# TODO

## Step 1: Update project settings
- [ ] Fix studyai/settings.py (analyze_ai already referenced; ensure WhiteNoise, STATICFILES_DIRS/ROOT, dotenv loading for GEMINI_API_KEY)

## Step 2: Fix main URL routing
- [ ] Ensure studyai/urls.py includes analyze_ai at path 'analyze-ai/'

## Step 3: Create analyze_ai app from scratch
- [ ] Create analyze_ai/__init__.py, apps.py, models.py, views.py, urls.py
- [ ] Create templates/analyze_ai/dashboard.html

## Step 4: Fix accounts app to match spec
- [ ] Update accounts/models.py
- [ ] Replace accounts/views.py with register_view/login_view/logout_view
- [ ] Replace accounts/forms.py with RegisterForm/LoginForm
- [ ] Ensure accounts/urls.py routes match spec
- [ ] Replace templates/accounts/register.html and templates/accounts/login.html

## Step 5: Fix helping_ai app to match spec
- [ ] Replace helping_ai/views.py with chat_view + ask_question (JSON body parsing)
- [ ] Replace helping_ai/urls.py endpoints
- [ ] Ensure templates/helping_ai/chat.html matches spec (AJAX CSRF)

## Step 6: Fix mcq_ai app to match spec
- [ ] Ensure mcq_ai/models.py matches spec and adds percentage property
- [ ] Replace mcq_ai/views.py with upload_view/generate_mcq/save_result
- [ ] Create mcq_ai/urls.py
- [ ] Create templates/mcq_ai/quiz.html

## Step 7: Fix static files
- [ ] Create static/css/style.css with required sections
- [ ] Create static/js/main.js to auto-hide Django messages

## Step 8: Verify vercel.json + build script
- [ ] Ensure vercel.json routes are correct
- [ ] Ensure build_files.sh installs deps + collectstatic + migrate

## Step 9: Verify requirements
- [ ] Ensure requirements.txt has only allowed packages (no pins)

## Step 10: Run locally
- [ ] python manage.py makemigrations
- [ ] python manage.py migrate
- [ ] python manage.py runserver


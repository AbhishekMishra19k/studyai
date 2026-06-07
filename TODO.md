# TODO - Helping AI module (Django + Gemini)

- [ ] Inspect existing Helping AI app structure (done: views/urls/models/templates reviewed)
- [x] Implement DB model for chat history (`HelpingAIChat`) linked to logged-in user
- [x] Add Gemini configuration to settings (GEMINI_API_KEY)
- [ ] Implement views:
  - [ ] `HelpingAIChatPageView` to render chat page with subject filter + history
  - [ ] `HelpingAIAskView` to accept POST question + subject, call Gemini, save answer, return JSON
- [x] Update `helping_ai/urls.py` to add:
  - [ ] GET `/helping-ai/` chat UI
  - [ ] POST `/helping-ai/ask/` AJAX endpoint
- [ ] Add template `helping_ai/templates/helping_ai/helping_ai_chat.html` with:
  - [ ] Beautiful chat bubbles UI
  - [ ] Subject filter (Maths/Physics/Chemistry)
  - [ ] Chat history rendering
  - [ ] JS hook for sending messages
- [x] Add front-end JavaScript (inline or separate) to:
  - [ ] POST to ask endpoint
  - [ ] Append chat bubbles
  - [ ] Show loading and errors
- [ ] Add Gemini API call code (free Gemini API)
- [x] Run migrations and verify per-user chat history persistence


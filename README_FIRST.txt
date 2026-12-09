SJC SMARTBOT - WINDOWS QUICK START

1. Extract this ZIP to:
   C:\wamp64\www\smart_bot

2. Copy your four official PDFs into:
   C:\wamp64\www\smart_bot\documents

3. Open PowerShell and run:
   cd C:\wamp64\www\smart_bot\backend
   py -m pip install -r requirements.txt
   py -m uvicorn main:app --reload

4. Keep that PowerShell window open.

5. Open this URL in Chrome:
   http://localhost/smart_bot/frontend/

6. Test with a question whose answer is definitely present in one of your PDFs.

IMPORTANT LIMITATIONS
- This package works locally without an API key and searches the supplied PDFs.
- It is a document-based chatbot, not a full ChatGPT/LLM service.
- For fluent AI-generated answers, an authorized API connection must be configured by your teacher/project supervisor or parent/guardian. API usage may incur costs.
- Never put an API key in frontend files, GitHub, screenshots, or chat messages.
- The Head of Department's name will only be returned if it is present in the PDFs you add.

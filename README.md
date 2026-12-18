# RAG Interview Academy

A Streamlit learning website covering all 14 RAG topics, with topic search, completion tracking, mock interview quizzes, and Python code examples.

## Run locally

1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Create and activate a virtual environment (recommended).
4. Install dependencies:

  python -m venv venv
  .\venv\Scripts\Activate.ps1
  python -m pip install --upgrade pip

   pip install streamlit
   pip install langchain
   pip install langchain-community
   pip install sentence-transformers
   pip install redis
   pip install pymupdf
   pip list
   python --version

   Save dependencies
   pip freeze > requirements.txt

   Quick reference
      Task	Command
      Create environment	python -m venv venv
      Activate	.\venv\Scripts\Activate.ps1
      Deactivate	deactivate
      Install package	pip install package_name
      List packages	pip list
      Save dependencies	pip freeze > requirements.txt
      Install dependencies	pip install -r requirements.txt

   ```bash
   pip install -r requirements.txt
   ```

5. Start the website:

   ```bash
   streamlit run app.py
   ```

6. Open the local URL printed by Streamlit (usually http://localhost:8501).

## Files

- `app.py` — Streamlit user interface and interactions.
- `content.json` — all 14 topics, explanations, examples, interview answers, and code snippets.
- `requirements.txt` — Python dependencies.

## Notes

- Progress is stored in the current Streamlit session. For persistent progress across browsers or devices, add a database and user authentication.
- The mock interview creates a 10-question practice set. It is a multiple-choice concept check; the full interview-ready answers remain available in the learning modules.
- Code snippets are learning examples. Configure credentials, vector index schemas, and production security before connecting to real services.
"# Interview Academy" 

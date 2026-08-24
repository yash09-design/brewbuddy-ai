# BrewBuddy AI — Streamlit Community Cloud

## Deploy
1. Upload this project to your GitHub repository.
2. In Streamlit Community Cloud, create an app from the repository and select `app.py`.
3. Open the app's **Settings → Secrets** and add:
```toml
GEMINI_API_KEY = "YOUR_KEY"
```
4. Deploy.

Never commit your real API key to GitHub.

**Academy note:** This Streamlit version is for a hosted demo. Check the exact Academy codelab requirements before using its URL as official submission proof; if the codelab requires Cloud Run, follow that required deployment path.

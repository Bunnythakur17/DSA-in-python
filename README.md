# Simple Flask Login Page (Demo)

This small demo provides a simple login page using Flask.

Files added:

- `app.py` — Flask application with routes for `/login`, `/dashboard`, `/logout`.
- `templates/login.html` — login form.
- `templates/dashboard.html` — a simple protected page.
- `static/style.css` — basic styling.
- `requirements.txt` — dependencies.

Demo credentials (for local testing only):

- username: `admin`
- password: `password`

Quick start (PowerShell on Windows):

```powershell
# (optional) create & activate venv
python -m venv myenv
.\myenv\Scripts\Activate.ps1
pip install -r requirements.txt
# Run the app
python app.py
```

Open http://127.0.0.1:5000 in your browser.

Notes:
- This is a demo. Do not use the demo credentials or secret key in production.
- Replace session-based demo auth with a proper user store and password hashing.

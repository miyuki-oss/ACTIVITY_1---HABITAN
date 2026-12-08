# ACTIVITY_1---HABITAN

Week 13: Django Views & Form Handling — CSRF-protected guestbook.

## Setup (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:DJANGO_SECRET_KEY = (python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())")
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/` to use the guestbook.

Run the tests with:

```powershell
python manage.py test myapp
```

The optional SMS test page is at `/test-sms/`. Set `TEXTBEE_API_KEY` and
`TEXTBEE_DEVICE_ID` in the environment before using it. Do not commit credentials,
local environment files, virtual environments, or the local SQLite database.


# DISCLAIMER ON AI USE: COPILOT WAS ONLY USED FOR GIT UPLOAD AND README SCRIPT

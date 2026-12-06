# Job Application Tracker

A beginner-friendly full-stack web application to organize job applications in one place.

## Features
- Add, view, edit, and delete job applications
- Track status: Wishlist, Applied, Online Assessment, Interview, Offer, Rejected
- Save company, role, job link, location, applied date, deadline, and notes
- Dashboard counts for each application status
- Search by company, role, or location
- Filter applications by status
- SQLite database (created automatically)

## Tech stack
- Python and Flask
- Flask-SQLAlchemy
- SQLite
- HTML, CSS, Bootstrap

## Run locally
1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Create and activate a virtual environment.

### Windows PowerShell
```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
```

4. Install packages:
```powershell
python -m pip install -r requirements.txt
```

5. Start the application:
```powershell
python app.py
```

6. Open http://127.0.0.1:5000 in your browser.

The SQLite database is created automatically when the app starts. Your records are stored locally in the instance folder.

## Project structure
```text
job_application_tracker/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   ├── base.html
│   ├── index.html
│   └── form.html
└── static/
    └── style.css
```

## Future improvements
- User login and registration
- Email reminders for interview dates
- Export applications to CSV
- Charts showing application progress

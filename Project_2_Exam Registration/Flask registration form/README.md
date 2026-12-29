# RegisterHub – Registration and Application Management System

RegisterHub is a web-based registration and application management system built using Python, Flask, SQLAlchemy, and SQLite.

The application provides separate portals for applicants and administrators. Applicants can register, log in, and submit applications, while administrators can review submissions and accept or decline them.

## Tech Stack

- **Backend:** Python, Flask
- **Database:** SQLite
- **ORM:** SQLAlchemy
- **Forms:** Flask-WTF
- **Frontend:** HTML, CSS, JavaScript
- **Templating:** Jinja2

## Key Features

- User registration and login.
- Password hashing and session management.
- Application form submission.
- Database operations using SQLAlchemy.
- Separate administrator login.
- Admin dashboard for reviewing applications.
- Accept and decline application functionality.
- Application status tracking in the database.
- Flash notifications and form validation.
- CSRF protection.

## Database

The project uses SQLite with three main SQLAlchemy models:

- **User:** Stores applicant account information.
- **Admin:** Stores administrator credentials.
- **Application:** Stores submitted application details and review status.

SQLAlchemy is used to create, insert, retrieve, filter, and update database records.

## Project Structure

```text
Flask Registration Form/
│
├── app.py
├── forms.py
├── instance/
│   └── users.db
├── templates/
├── static/
│   ├── css/
│   └── js/
└── README.md
```

## Development Note

The Python backend, Flask routes, authentication logic, and database programming were developed by me.

**OpenAI Codex** was used as an AI-assisted development tool for much of the HTML and CSS implementation and frontend styling.

The project was also an opportunity to practise backend development, database querying, SQLAlchemy ORM, application workflows, and debugging.

## Running Locally

Install the required packages:

```bash
pip install Flask Flask-SQLAlchemy Flask-WTF email-validator
```

Run the application:

```bash
python app.py
```

Open `http://127.0.0.1:5000/` in your browser.

---

**Project Type:** Backend Web Development  
**Primary Language:** Python  
**Database:** SQLite  
**ORM:** SQLAlchemy
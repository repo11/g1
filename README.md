# STEM Quiz and Feedback System

A monolithic Django academic project using SQLite, Django templates, forms, ORM, built-in authentication, and session-based login. It includes student registration, subject browsing, quizzes with instant feedback, score history, performance reports, and staff dashboards.

## Run locally

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

No JWT, token authentication, REST API, or separate frontend is used.

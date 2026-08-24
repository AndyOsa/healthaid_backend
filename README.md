# healthaid_backend

This is a Django REST Framework backend application designed for a pregnancy tracking mobile app. It manages pregnancies, baby kick counters, doctor appointments, and medications.

## Technical Stack
- Python 3
- Django & Django REST Framework (DRF)
- SQLite3 (Database)

## Database Setup & Installation

If you are running the project locally for the first time, install requirements and apply database migrations:

```bash
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

## Available API Endpoints

All endpoints require authentication and support full CRUD operations:

- **Pregnancy Profiles:** `GET /api/pregnancy/info/`
- **Baby Kick Counters:** `GET, POST /api/pregnancy/kicks/`
- **Doctor Appointments:** `GET, POST /api/pregnancy/appointments/`
- **Medication Schedules:** `GET, POST /api/pregnancy/medications/`

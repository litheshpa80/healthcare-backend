# Healthcare Backend API

A REST API built with Django, Django REST Framework, PostgreSQL and JWT authentication.

## Features
- User registration and JWT login/refresh.
- Patient CRUD with ownership enforced: users can see and manage only their own patients.
- Doctor directory: authenticated users can list and view all doctors; only the creator can update or delete a doctor record.
- Patient-doctor assignment with duplicate prevention and patient ownership validation.
- Django ORM models, migrations, validation and JSON error responses.
- Environment-based configuration for secrets and database connection.
- Automated API tests.

## Technology
Python 3.12+, Django 5.2, Django REST Framework 3.16, Simple JWT, PostgreSQL 16+.

## Project structure
- accounts/: custom email-based user model, registration and login
- config/: project settings and root URL configuration
- doctors/: doctor model and CRUD API
- mappings/: patient-doctor assignments
- patients/: patient model and CRUD API
- postman/: importable Postman collection
- manage.py, requirements.txt, docker-compose.yml, .env.example, verify.ps1

## Setup (Windows PowerShell)

1. Install Python 3.12+ and PostgreSQL 16+ (or Docker Desktop).
2. Open this folder in PowerShell.
3. Create and activate a virtual environment:

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt

4. Create your environment file:

    Copy-Item .env.example .env

5. Update SECRET_KEY and DATABASE_URL in .env. Example for a local PostgreSQL installation:

    SECRET_KEY=replace-with-a-long-random-secret
    DEBUG=True
    ALLOWED_HOSTS=127.0.0.1,localhost
    DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@127.0.0.1:5432/healthcare_db
    ACCESS_TOKEN_MINUTES=60
    REFRESH_TOKEN_DAYS=7

6. Create the PostgreSQL database:

    CREATE DATABASE healthcare_db;

7. Apply migrations and start the API:

    python manage.py migrate
    python manage.py check
    python manage.py runserver

The API is available at http://127.0.0.1:8000/.

## Alternative: Docker PostgreSQL

The included docker-compose.yml starts PostgreSQL 16 on port 5432 with database healthcare_db, username postgres, and password postgres (development only). Start it using:

    docker compose up -d db

Use the matching DATABASE_URL in .env. Do not use the example password outside local development.

## Authentication
- POST /api/auth/register/
- POST /api/auth/login/
- POST /api/auth/refresh/

Send the JWT access token on protected requests using:
    Authorization: Bearer <access_token>

Registration JSON:
    {"name":"Lithesh","email":"lithesh@example.com","password":"Use-A-Strong-Password-123!"}

Login JSON:
    {"email":"lithesh@example.com","password":"Use-A-Strong-Password-123!"}

Login returns access and refresh JWTs.

## API endpoints

All patient, doctor and mapping endpoints require JWT authentication.

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /api/auth/register/ | Register user |
| POST | /api/auth/login/ | Obtain JWT pair |
| POST | /api/auth/refresh/ | Refresh access token |
| POST | /api/patients/ | Create patient |
| GET | /api/patients/ | List current user's patients |
| GET | /api/patients/<id>/ | Retrieve own patient |
| PUT/PATCH | /api/patients/<id>/ | Update own patient |
| DELETE | /api/patients/<id>/ | Delete own patient |
| POST | /api/doctors/ | Create doctor |
| GET | /api/doctors/ | List doctors |
| GET | /api/doctors/<id>/ | Retrieve doctor |
| PUT/PATCH | /api/doctors/<id>/ | Update doctor (creator only) |
| DELETE | /api/doctors/<id>/ | Delete doctor (creator only) |
| POST | /api/mappings/ | Assign doctor to patient |
| GET | /api/mappings/ | List assignments for current user's patients |
| GET | /api/mappings/<patient_id>/ | List doctors assigned to a patient |
| DELETE | /api/mappings/<mapping_id>/ | Remove a doctor assignment |

## Example request bodies

Patient:
    {"name":"Ravi Kumar","age":35,"gender":"M","phone":"9876543210","address":"Bengaluru, Karnataka"}

Doctor:
    {"name":"Meera Sharma","specialization":"Cardiology","email":"meera@example.com","phone":"9876501234","experience_years":10}

Mapping:
    {"patient":1,"doctor":1}

## Validation and permissions
- Email addresses are normalized to lowercase and must be unique.
- Passwords are validated with Django password validators and stored as hashes.
- Patient age must be between 0 and 120.
- A user can only read/update/delete their own patients.
- Doctors can be read by authenticated users; only the creator can update/delete a doctor.
- A mapping can only be created for a patient owned by the authenticated user.
- Duplicate patient-doctor assignments are rejected by serializer and database constraint.
- Deleting a patient or doctor cascades to related mappings.

## Run tests

    python manage.py check
    python manage.py makemigrations --check --dry-run
    python manage.py test --verbosity 2

Or run .\verify.ps1 after activating the virtual environment and configuring PostgreSQL.

## Postman

Import postman/Healthcare_Backend.postman_collection.json into Postman. The collection covers authentication, patient CRUD, doctor CRUD and mappings. Set the collection variable baseUrl if the server is not at http://127.0.0.1:8000.

## Security notes
- .env is ignored by Git and excluded from the submission.
- Replace the example secret and database password before deployment.
- Set DEBUG=False, configure ALLOWED_HOSTS, HTTPS and production database credentials for deployment.
- This is an educational assignment; production healthcare systems need additional privacy, audit, encryption, backup and regulatory controls.

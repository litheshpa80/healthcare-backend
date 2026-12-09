# Verification Report

Verification performed on the user's Windows PC through Remote Desktop Commander.

## Environment
- Windows 64-bit
- Python 3.12.4
- Django 5.2.20
- Django REST Framework 3.16.1
- Simple JWT 5.5.1
- PostgreSQL 18.4
- PostgreSQL driver: psycopg 3.3.10

## Final results

| Check | Result |
|---|---|
| Dependency installation | PASS |
| Django system check | PASS - no issues |
| Migration consistency | PASS - no changes detected |
| PostgreSQL cluster startup | PASS |
| PostgreSQL database creation | PASS |
| PostgreSQL connection | PASS - PostgreSQL 18.4 |
| Database migrations | PASS |
| Django API test suite on PostgreSQL | PASS - 17 tests, 0 failures |
| Test database creation and cleanup | PASS |

The PostgreSQL-backed test run used Django's test database named test_healthcare_db. The test database was created, all migrations were applied, 17 tests ran successfully, and the test database was destroyed after the run.

## Test coverage

- Registration, email normalization, duplicate email rejection and JWT login.
- Patient create/list/detail/update/delete, input validation, authentication requirement and per-user record isolation.
- Doctor create/list/detail/update/delete and creator-only update/delete permissions.
- Mapping create/list/list-by-patient/delete, duplicate prevention and patient ownership enforcement.

## Local database note

A separate PostgreSQL 18.4 development cluster was created for this assignment in the local pgdata folder and listens only on 127.0.0.1:55432. Local trust authentication is enabled only for this isolated local development cluster. Do not expose it to a network or use this authentication configuration in production.

The local .env containing the test-only secret and database URL is excluded from the submission ZIP. Use .env.example to create your own environment file.

# FastAPI Task Manager API

A backend REST API for managing tasks with secure user authentication using JWT.

This project demonstrates a clean FastAPI architecture with authentication, database integration, and RESTful API design.

---

##  Features

* User registration and login (JWT authentication)
* Secure password hashing (Passlib)
* Create, read, update, and delete tasks (CRUD)
* User-specific task ownership and access control
* SQLite database (lightweight and easy setup)

---

##  Tech Stack

* FastAPI
* SQLAlchemy
* SQLite
* python-jose (JWT)
* Passlib

---

##  Project Structure

```
backend/
├── auth/
├── routes/
├── database.py
├── main.py
├── models.py
├── schemas.py
```

---

##  Setup

```bash
git clone https://github.com/hazhopkins1-create/fastapi-task-manager.git
cd fastapi-task-manager

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt

uvicorn backend.main:app --reload
```

---

##  API Docs

http://127.0.0.1:8000/docs

---

##  Endpoints

* POST /auth/register
* POST /auth/login
* GET /tasks
* POST /tasks
* PUT /tasks/{id}
* DELETE /tasks/{id}

---

##  Authentication

Use JWT token from `/auth/login` in Swagger "Authorize"

---

##  Future Improvements

* PostgreSQL
* Docker
* Frontend
* Deployment

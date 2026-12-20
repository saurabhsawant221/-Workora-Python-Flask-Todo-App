# To-Do Web App with Flask

## Workora Python Development Internship - Task 7

A simple and user-friendly task management web application built using Python, Flask and SQLite.

## Features

- Add tasks with optional due dates.
- Mark tasks as completed.
- Undo completed tasks.
- Delete tasks.
- Store tasks permanently using SQLite.
- Validate empty, duplicate and excessively long titles.
- Validate invalid and past due dates.
- Automatically sort tasks by completion status and due date.
- REST-style JSON API.
- Friendly error messages.

## Technologies Used

- Python 3.13
- Flask 3.1.3
- SQLite
- HTML5
- CSS3
- Jinja2
- Git and GitHub

## Project Structure

    starter/
    |-- app.py
    |-- db.py
    |-- forms.py
    |-- schema.sql
    |-- check.py
    |-- requirements.txt
    |-- README.md
    |-- .gitignore
    |-- static/
    |-- templates/
    |-- screenshots/

## Installation and Setup

Create a virtual environment:

    python -m venv .venv

Activate it on Windows PowerShell:

    .\.venv\Scripts\Activate.ps1

Install dependencies:

    python -m pip install -r requirements.txt

Run the application locally:

    python -m flask --app app run --debug

Open your browser:

    http://127.0.0.1:5000

## JSON API

Endpoint:

    GET /api/tasks

Example response:

    {
      "count": 1,
      "open": 1,
      "tasks": [
        {
          "id": 1,
          "title": "Complete Workora Internship",
          "due": "2026-12-25",
          "done": false,
          "created": "2026-12-20 08:56:06"
        }
      ]
    }

## Screenshots

### Application Dashboard

![Dashboard](screenshots/01-dashboard.png)

### Completed Task

![Completed Task](screenshots/02-completed-task.png)

### Form Validation

![Validation](screenshots/03-validation.png)

### JSON API

![JSON API](screenshots/04-json-api.png)

## Automated Testing

Run:

    python check.py

Result:

    16 of 16 checks passed.

All seven programming TODOs have been implemented successfully.

## Security

- Parameterized SQL queries.
- Server-side input validation.
- No hardcoded secret key.
- POST requests for task modifications.
- Friendly 404 error handling.

For public deployment, disable debug mode and configure SECRET_KEY
as an environment variable. This application is intended for practice
data and does not include user authentication.

## Internship

Organization: Workora

Domain: Python Development

Task: 7 - To-Do Web App with Flask

Status: Implementation Complete

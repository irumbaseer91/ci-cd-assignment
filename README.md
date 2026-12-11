
# Python Calculator – CI/CD Project

A Python calculator application with a Flask web interface, automated testing, and a CI/CD pipeline using GitHub Actions and Render.

## Features

- Addition
- Subtraction
- Multiplication
- Division
- Division-by-zero error handling
- Flask-based web interface
- Automated unit and application tests
- Continuous Integration with GitHub Actions
- Application packaging and artifact upload
- Automated deployment to Render

## Technologies Used

- Python 3.11
- Flask
- Gunicorn
- Pytest
- Git and GitHub
- GitHub Actions
- Render

## Project Structure

    ci-cd-assignment/
    │
    ├── .github/
    │   └── workflows/
    │       └── ci.yml
    │
    ├── app.py
    ├── calculator.py
    ├── test_calculator.py
    ├── test_app.py
    ├── requirements.txt
    ├── .gitignore
    └── README.md

## Run the Application Locally

### 1. Clone the repository

    git clone url (https://github.com/irumbaseer91/ci-cd-assignment)
    cd ci-cd-assignment

### 2. Create a virtual environment

    python -m venv venv

### 3. Activate the virtual environment

Windows PowerShell:

    .\venv\Scripts\Activate.ps1

### 4. Install dependencies

    pip install -r requirements.txt

### 5. Start the Flask application

    python app.py

Open your browser and visit:

    http://127.0.0.1:5000

## Run Automated Tests

Run all tests using:

    pytest -v

The tests cover calculator operations and Flask application functionality.

## CI/CD Pipeline

GitHub Actions automates the following steps whenever code is pushed to the main branch or a pull request is created:

1. Checkout the source code.
2. Set up Python 3.11.
3. Install project dependencies.
4. Run automated tests using pytest.
5. Build the application ZIP package.
6. Upload the release artifact.
7. Check deployment conditions.
8. Trigger Render deployment after a successful push to main.

If the automated tests fail, the workflow stops before deployment.

## Deployment

The Flask application is deployed using Render.

- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`
- Deployment trigger: GitHub Actions using a Render Deploy Hook.

## Live Application

[ Render application URL ](https://ci-cd-calculator.onrender.com)

## Purpose

This project demonstrates practical CI/CD concepts, including automated testing, application packaging, artifact management, and continuous deployment.

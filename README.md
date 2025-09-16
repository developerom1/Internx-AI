# InternX-AI Career Roadmap Generator

A professional web app for generating personalized career roadmaps using AI-like templates, with PDF download functionality.

## Features

- Input candidate details (Name, Current Role, CTC, Desired Role, CTC)
- Generate personalized roadmap highlighting how InternX-AI helps achieve goals
- Download generated roadmap as PDF
- Professional UI/UX with Bootstrap

## Installation

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Run the app: `python app.py`
4. Open http://127.0.0.1:5000 in your browser

## Deployment

### Heroku

1. Install Heroku CLI
2. Login: `heroku login`
3. Create app: `heroku create your-app-name`
4. Push to Heroku: `git push heroku main`
5. Open app: `heroku open`

### Local Deployment

- Run `python app.py` and access at http://127.0.0.1:5000

## Usage

1. Fill in candidate details
2. Click "Generate Roadmap"
3. View the generated roadmap
4. Download PDF for sharing

## Technologies

- Flask (Backend)
- Bootstrap (Frontend)
- ReportLab (PDF Generation)
- Python (AI Template Logic)

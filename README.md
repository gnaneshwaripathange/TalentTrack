# TalentTrack – Cricket Athlete Performance Management System

## Project Overview

TalentTrack is a web-based Cricket Athlete Performance Management System developed using Django. It provides a platform for athletes and coaches to manage cricket profiles, record match performances, and monitor player progress.

## Features

- Athlete Registration and Login
- Coach Registration and Login
- Separate Athlete and Coach Dashboards
- Cricket Performance Entry
- Performance History
- Pending Performance Management
- Role-Based Navigation
- User Authentication

## Technologies Used

- **Backend:** Python, Django
- **Frontend:** HTML, CSS
- **Database:** PostgreSQL
- **Version Control:** Git and GitHub

## Project Structure

```text
TalentTrack/
│
├── athletes/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   └── urls.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/gnaneshwaripathange/TalentTrack.git
```

2. Navigate to the project folder:

```bash
cd TalentTrack
```

3. Install the required packages:

```bash
pip install -r requirements.txt
```

4. Configure the required environment variables in a `.env` file, including `SECRET_KEY`, `DEBUG`, and `DATABASE_URL`.

5. Apply database migrations:

```bash
python manage.py migrate
```

6. Start the development server:

```bash
python manage.py runserver
```

7. Open your browser and visit:

```text
http://127.0.0.1:8000/
```

## Purpose

The main goal of TalentTrack is to simplify cricket athlete performance management and help coaches monitor and review player performance records.

## Author

**Gnaneshwari Pathange**

GitHub: https://github.com/gnaneshwaripathange
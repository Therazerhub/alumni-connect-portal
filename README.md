# AlumniConnect — College Alumni & Placement Portal

A Django-based Alumni Networking & Placement Referral Portal that connects **new-batch students** with **college alumni seniors** for career mentorship, job referrals, and placement vacancies.

## Core Features
- **Role-Based Profiles (`Student` / `Alumni`):** Profile creation with full name, batch year, department, designation, company name, location, skills, bio, LinkedIn/GitHub links, and referral availability.
- **Multi-Criteria Search Directory:** Search alumni and students by **Name / Skill**, **Designation** (e.g., Software Engineer, PM), **Company Name** (e.g., Google, Razorpay), and **Location** (e.g., Bengaluru, Pune).
- **LinkedIn-Style Connection Requests:** Send requests with a personalized note, accept/decline incoming requests, withdraw sent requests, and view your connected network.
- **Vacancy & Referral Board:** Alumni can post Full-Time, Internship, or Referral Drive openings. Students can filter by designation, company, or location and click **Message Senior** to request a referral directly.
- **Direct Messaging:** Split-pane inbox with vacancy context banners and near-real-time short polling (4-second interval).

## Tech Stack
- **Backend:** Python 3.12, Django 6.1 (MVT architecture)
- **Database:** SQLite (`db.sqlite3`)
- **Frontend:** Semantic HTML5, custom monochrome design system (`static/css/portal.css`), GSAP 3.12 staggered animations

## Setup & Run
```bash
cd alumni-portal
python3 -m venv .venv
source .venv/bin/activate
pip install django pillow
python manage.py migrate
python populate_demo.py
python manage.py runserver 8000
```

## Demo Accounts (Password: `demo1234`)
- **Junior Student:** `arjun_2026` (Final Year CS, Batch 2026)
- **Senior Alumni @ Google:** `rohan_google` (Software Engineer II, Bengaluru)
- **Senior Alumni @ Razorpay:** `kabir_razorpay` (Backend Engineer, Bengaluru)
- **Senior Alumni @ Microsoft:** `ananya_msft` (Senior PM, Hyderabad)

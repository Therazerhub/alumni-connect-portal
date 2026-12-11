# Presentation Guide — AlumniConnect

## 30-Second Elevator Pitch
"AlumniConnect is a college-exclusive LinkedIn and placement referral portal built in Django. Juniors often struggle to reach seniors for referrals or guidance. Our portal lets students search verified alumni by **designation, company, and location**, send **connection requests** with a note, browse **alumni-posted vacancies**, and **message seniors directly**."

## 2-Minute Demo Arc (What to Click & Say)
1. **Landing Page (`/`):** Show the live stats (Verified Alumni, Active Vacancies, Connections Made) and explain the problem: cold-messaging on LinkedIn rarely works, whereas college alumni are happy to help their own juniors.
2. **1-Click Login (`/login/`):** Click **"Junior Student"** (`arjun_2026`) to log in instantly without typing passwords live.
3. **Directory Search (`/directory/`):** Filter by `Company = Google` or `Location = Bengaluru` or `Designation = Software Engineer`. Show how `Rohan Mehta` appears with his skills and **"Open to Referrals"** badge. Click **Connect**!
4. **Vacancy Board (`/vacancies/`):** Show the openings posted by alumni. Click **"Message Senior"** on Google's Software Engineer referral opening — notice how the chat opens with a pre-filled referral message!
5. **Switch to Senior View:** Sign out, click **"Senior @ Google"** (`rohan_google`) on `/login/`. Show the **Network** badge notification, accept the student's connection request, and reply in **Messages**.

## What to Skip in a Short Demo
- Skip live user registration (`register/`), since demo accounts are pre-populated.
- Skip Django `/admin/` unless the professor specifically asks to see the backend database tables.

## Framework Translation (Django Concepts in This Project)
- **Model (`portal/models.py`):** Python classes (`Profile`, `ConnectionRequest`, `Vacancy`, `Message`) that Django's ORM translates into SQLite tables.
- **View (`portal/views.py`):** Python functions that receive an HTTP request, query the database (e.g., `Profile.objects.filter(location__icontains=location)`), and return an HTML template.
- **Template (`templates/portal/*.html`):** HTML files using Django's template tags (`{% for %}`, `{% if %}`) to render live database records.

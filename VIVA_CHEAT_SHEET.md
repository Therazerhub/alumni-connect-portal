# Viva Cheat Sheet — 20 Quick Q&As

1. **Why did you choose Django instead of Flask?**
   Django includes a built-in ORM, authentication system, admin panel, and CSRF protection out of the box, which makes building a secure multi-user portal faster and cleaner.
2. **What architecture does Django follow?**
   MVT (Model–View–Template): Models handle database tables, Views handle business logic, and Templates handle the HTML UI.
3. **How do you store student vs. alumni roles?**
   We use a `Profile` model linked via `OneToOneField` to Django's built-in `User` model, with a `role` field (`student` or `alumni`).
4. **How does the search by designation, company, and location work?**
   In `views.py`, we chain Django ORM `.filter()` queries using `__icontains` (case-insensitive substring match) and `Q` objects for multi-field keyword search.
5. **How do LinkedIn-style connection requests work in the database?**
   `ConnectionRequest` has `sender` and `receiver` ForeignKeys to `User`, a `note`, and a `status` (`pending`, `accepted`, `rejected`), with `unique_together` to prevent duplicate requests.
6. **How did you prevent users from sending duplicate connection requests?**
   We check both directions (`sender=A, receiver=B` OR `sender=B, receiver=A`) before creating a new `ConnectionRequest`.
7. **How does the messaging system update?**
   Messages are stored in the `Message` model and fetched via a lightweight AJAX/fetch short-polling endpoint (`/messages/<username>/poll/`) every 4 seconds.
8. **Why short-polling instead of WebSockets?**
   Short-polling works over standard HTTP with zero extra server dependencies (no Redis or Daphne required), keeping deployment simple for an academic project.
9. **How is a vacancy linked to a referral message?**
   The `Message` model has an optional `ForeignKey` to `Vacancy`, so clicking "Message Senior" on a job card attaches that vacancy as context.
10. **How do you protect against CSRF attacks?**
    Every POST form includes Django's `{% csrf_token %}` tag, verified by `CsrfViewMiddleware`.
11. **How do you ensure unauthenticated users can't access the directory?**
    All internal views are decorated with `@login_required`, which redirects guests to `/login/`.
12. **What database is used?**
    SQLite (`db.sqlite3`) via Django's ORM, which is zero-config and portable, and can be swapped to PostgreSQL in `settings.py`.
13. **How do you prevent SQL injection?**
    Django's ORM uses parameterized queries automatically for all `.filter()` and `.get()` calls.
14. **How do you handle unread message and pending request badges in the navbar?**
    A custom context processor (`portal/context_processors.py`) injects `pending_requests_count` and `unread_messages_count` into every template.
15. **How do you populate test data for the demo?**
    A standalone script `populate_demo.py` seeds 5 alumni, 2 students, connections, vacancies, and sample messages idempotently using `get_or_create`.

# System & Database Architecture

## Entity-Relationship Diagram (Mermaid)

```mermaid
erDiagram
    USER ||--|| PROFILE : has
    USER ||--o{ CONNECTION_REQUEST : sends
    USER ||--o{ CONNECTION_REQUEST : receives
    USER ||--o{ VACANCY : posts
    USER ||--o{ MESSAGE : sends
    USER ||--o{ MESSAGE : receives
    VACANCY ||--o{ MESSAGE : context_for

    PROFILE {
        int id PK
        int user_id FK
        string role "student | alumni"
        string full_name
        int batch_year
        string department
        string company
        string designation
        string location
        string skills
        bool open_to_referrals
    }

    CONNECTION_REQUEST {
        int id PK
        int sender_id FK
        int receiver_id FK
        string note
        string status "pending | accepted | rejected"
    }

    VACANCY {
        int id PK
        int posted_by_id FK
        string title
        string company
        string location
        string job_type "full_time | internship | referral"
        string compensation
        bool is_active
    }

    MESSAGE {
        int id PK
        int sender_id FK
        int receiver_id FK
        int vacancy_id FK "nullable"
        text body
        bool is_read
    }
```

## Request Flow (MVT)
```
Browser -> urls.py -> views.py (@login_required) -> models.py (SQLite ORM) -> templates/portal/*.html
```

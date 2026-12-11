import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'alumni_core.settings')
django.setup()

from django.contrib.auth.models import User
from portal.models import ConnectionRequest, Message, Profile, Vacancy


def run():
    alumni_data = [
        {
            'username': 'rohan_google',
            'email': 'rohan.mehta@example.com',
            'full_name': 'Rohan Mehta',
            'role': 'alumni',
            'batch_year': 2021,
            'department': 'Computer Science',
            'company': 'Google',
            'designation': 'Software Engineer II',
            'location': 'Bengaluru',
            'skills': 'Python, Go, Distributed Systems, Kubernetes',
            'bio': 'Working on Cloud Storage infra at Google Bengaluru. Happy to review resumes and refer strong backend candidates from our college.',
            'open_to_referrals': True,
        },
        {
            'username': 'ananya_msft',
            'email': 'ananya.rao@example.com',
            'full_name': 'Ananya Rao',
            'role': 'alumni',
            'batch_year': 2020,
            'department': 'Information Technology',
            'company': 'Microsoft',
            'designation': 'Senior Product Manager',
            'location': 'Hyderabad',
            'skills': 'Product Strategy, SQL, System Design, Analytics',
            'bio': 'PM at Microsoft Azure. Ping me if you are preparing for APM/PM interviews or want product sense mock sessions.',
            'open_to_referrals': True,
        },
        {
            'username': 'kabir_razorpay',
            'email': 'kabir.singh@example.com',
            'full_name': 'Kabir Singh',
            'role': 'alumni',
            'batch_year': 2022,
            'department': 'Computer Science',
            'company': 'Razorpay',
            'designation': 'Backend Engineer',
            'location': 'Bengaluru',
            'skills': 'Python, Django, PostgreSQL, Redis, Payments',
            'bio': 'Building high-throughput checkout APIs. Always glad to help juniors crack backend interviews.',
            'open_to_referrals': True,
        },
        {
            'username': 'sneha_zomato',
            'email': 'sneha.kulkarni@example.com',
            'full_name': 'Sneha Kulkarni',
            'role': 'alumni',
            'batch_year': 2023,
            'department': 'Data Science',
            'company': 'Zomato',
            'designation': 'Data Scientist',
            'location': 'Gurugram',
            'skills': 'Python, PyTorch, SQL, Machine Learning',
            'bio': 'ML & recommendation systems at Zomato. Reach out for data science portfolio reviews.',
            'open_to_referrals': True,
        },
        {
            'username': 'vikram_tcs',
            'email': 'vikram.desai@example.com',
            'full_name': 'Vikram Desai',
            'role': 'alumni',
            'batch_year': 2019,
            'department': 'Electronics & CS',
            'company': 'TCS Digital',
            'designation': 'Cloud Architect',
            'location': 'Pune',
            'skills': 'AWS, Terraform, Python, DevOps',
            'bio': 'Helping freshers transition into cloud & DevOps roles in Pune.',
            'open_to_referrals': True,
        },
    ]

    student_data = [
        {
            'username': 'arjun_2026',
            'email': 'arjun.verma@college.edu',
            'full_name': 'Arjun Verma',
            'role': 'student',
            'batch_year': 2026,
            'department': 'Computer Science',
            'company': 'Final Year Student',
            'designation': 'Aspiring Backend Engineer',
            'location': 'Pune',
            'skills': 'Python, Django, SQL, DSA',
            'bio': 'Final year CS student preparing for 2026 placements. Looking for backend internships and referral guidance.',
            'open_to_referrals': False,
        },
        {
            'username': 'meera_2026',
            'email': 'meera.iyer@college.edu',
            'full_name': 'Meera Iyer',
            'role': 'student',
            'batch_year': 2026,
            'department': 'Information Technology',
            'company': 'Final Year Student',
            'designation': 'Aspiring Data Analyst',
            'location': 'Mumbai',
            'skills': 'Python, Pandas, SQL, PowerBI',
            'bio': 'Interested in Data Analytics and Product roles. Building projects in Python and SQL.',
            'open_to_referrals': False,
        },
    ]

    users = {}
    for item in alumni_data + student_data:
        user, created = User.objects.get_or_create(
            username=item['username'],
            defaults={'email': item['email']},
        )
        if created:
            user.set_password('demo1234')
            user.save()
        Profile.objects.update_or_create(
            user=user,
            defaults={k: v for k, v in item.items() if k not in ('username', 'email')},
        )
        users[item['username']] = user

    # Connections
    ConnectionRequest.objects.get_or_create(
        sender=users['arjun_2026'],
        receiver=users['kabir_razorpay'],
        defaults={'status': 'accepted', 'note': 'Hi Kabir! Would love to connect and learn about backend roles at Razorpay.'},
    )
    ConnectionRequest.objects.get_or_create(
        sender=users['meera_2026'],
        receiver=users['rohan_google'],
        defaults={'status': 'pending', 'note': 'Hi Rohan, I am from the 2026 IT batch looking for SWE internship guidance.'},
    )

    # Vacancies
    vacancies_seed = [
        {
            'posted_by': users['rohan_google'],
            'title': 'Software Engineer (University Grad)',
            'company': 'Google',
            'location': 'Bengaluru',
            'job_type': 'referral',
            'compensation': '28–34 LPA',
            'eligible_batches': '2025, 2026',
            'skills_required': 'Python, DSA, System Design, Go',
            'description': 'Internal referral opening for 2025/2026 CS & IT graduates. Strong DSA and backend project experience preferred. Message me with your resume link.',
            'apply_url': 'https://careers.google.com',
        },
        {
            'posted_by': users['kabir_razorpay'],
            'title': 'Backend Engineering Intern',
            'company': 'Razorpay',
            'location': 'Bengaluru',
            'job_type': 'internship',
            'compensation': '₹45,000 / mo',
            'eligible_batches': '2026',
            'skills_required': 'Python, Django, PostgreSQL, REST APIs',
            'description': '6-month internship with PPO opportunity in the Checkout API team. Direct referral for our college juniors.',
            'apply_url': 'https://razorpay.com/jobs',
        },
        {
            'posted_by': users['ananya_msft'],
            'title': 'Associate Product Manager',
            'company': 'Microsoft',
            'location': 'Hyderabad',
            'job_type': 'full_time',
            'compensation': '22–26 LPA',
            'eligible_batches': '2025, 2026',
            'skills_required': 'Product Sense, SQL, Wireframing, Analytics',
            'description': 'Looking for analytical final-year students who love building user-centric software.',
            'apply_url': 'https://careers.microsoft.com',
        },
        {
            'posted_by': users['vikram_tcs'],
            'title': 'Junior Cloud & DevOps Engineer',
            'company': 'TCS Digital',
            'location': 'Pune',
            'job_type': 'full_time',
            'compensation': '7.5–9 LPA',
            'eligible_batches': '2025, 2026',
            'skills_required': 'AWS, Linux, Python, Docker',
            'description': 'Hiring for Cloud Migration practice in Pune. Great starting role for freshers.',
            'apply_url': '',
        },
    ]

    for v in vacancies_seed:
        Vacancy.objects.get_or_create(
            posted_by=v['posted_by'],
            title=v['title'],
            company=v['company'],
            defaults=v,
        )

    # Sample Messages
    if not Message.objects.exists():
        Message.objects.create(
            sender=users['arjun_2026'],
            receiver=users['kabir_razorpay'],
            body='Hi Kabir! Thanks for accepting my connection request. I built two Django APIs and wanted to ask how to prepare for Razorpay backend rounds.',
        )
        Message.objects.create(
            sender=users['kabir_razorpay'],
            receiver=users['arjun_2026'],
            body='Hey Arjun! Glad to connect. Focus on database indexing, race conditions in payments, and clean REST design. Send me your resume once ready and I will refer you for the intern role.',
        )

    print('Demo data populated successfully! (Password for all demo users: demo1234)')


if __name__ == '__main__':
    run()

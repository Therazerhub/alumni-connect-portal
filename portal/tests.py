from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import ConnectionRequest, Message, Profile, Vacancy


class AlumniPortalTests(TestCase):
    def setUp(self):
        self.student = User.objects.create_user('stu1', 'stu1@college.edu', 'pass1234')
        Profile.objects.create(
            user=self.student, role='student', full_name='Test Student',
            batch_year=2026, location='Pune', designation='Aspiring SDE',
        )
        self.alumni = User.objects.create_user('alum1', 'alum1@company.com', 'pass1234')
        Profile.objects.create(
            user=self.alumni, role='alumni', full_name='Senior Alumni',
            batch_year=2021, company='Google', designation='Software Engineer',
            location='Bengaluru', skills='Python, Django',
        )
        self.vacancy = Vacancy.objects.create(
            posted_by=self.alumni,
            title='Backend Engineer',
            company='Google',
            location='Bengaluru',
            job_type='referral',
            description='Referral open for 2026 batch.',
        )

    def test_directory_search_by_designation_location_company(self):
        self.client.force_login(self.student)
        res = self.client.get(reverse('directory'), {
            'designation': 'Software',
            'location': 'Bengaluru',
            'company': 'Google',
        })
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, 'Senior Alumni')

        res_miss = self.client.get(reverse('directory'), {'location': 'London'})
        self.assertEqual(res_miss.status_code, 200)
        self.assertNotContains(res_miss, 'Senior Alumni')

    def test_connection_request_lifecycle(self):
        self.client.force_login(self.student)
        self.client.post(reverse('send_connection', args=[self.alumni.username]), {
            'note': 'Hello senior!',
        })
        req = ConnectionRequest.objects.get(sender=self.student, receiver=self.alumni)
        self.assertEqual(req.status, 'pending')

        self.client.force_login(self.alumni)
        self.client.post(reverse('respond_connection', args=[req.id, 'accept']))
        req.refresh_from_db()
        self.assertEqual(req.status, 'accepted')

    def test_vacancy_search_and_messaging(self):
        self.client.force_login(self.student)
        res = self.client.get(reverse('vacancies'), {'company': 'Google', 'location': 'Bengaluru'})
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, 'Backend Engineer')

        self.client.post(reverse('messages_thread', args=[self.alumni.username]), {
            'body': 'Hi, requesting referral!',
            'vacancy_id': self.vacancy.id,
        })
        self.assertEqual(Message.objects.filter(sender=self.student, receiver=self.alumni).count(), 1)

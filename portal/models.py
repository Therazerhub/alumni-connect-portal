from django.contrib.auth.models import User
from django.db import models
from django.db.models import Q


class Profile(models.Model):
    ROLE_CHOICES = [
        ('student', 'Student (New Batch)'),
        ('alumni', 'Alumni (Senior)'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=16, choices=ROLE_CHOICES, default='student')
    full_name = models.CharField(max_length=120)
    batch_year = models.PositiveIntegerField(default=2025)
    department = models.CharField(max_length=100, default='Computer Science')
    company = models.CharField(max_length=120, blank=True)
    designation = models.CharField(max_length=120, blank=True)
    location = models.CharField(max_length=120, blank=True)
    skills = models.CharField(max_length=250, blank=True, help_text='Comma-separated skills')
    bio = models.TextField(blank=True)
    linkedin_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    open_to_referrals = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['full_name']

    def __str__(self):
        return f"{self.full_name} ({self.get_role_display()} · {self.batch_year})"

    @property
    def is_alumni(self):
        return self.role == 'alumni'

    @property
    def initials(self):
        parts = [p[0].upper() for p in self.full_name.split() if p]
        return ''.join(parts[:2]) or self.user.username[:2].upper()

    @property
    def skills_list(self):
        return [s.strip() for s in self.skills.split(',') if s.strip()]

    def connection_status_with(self, other_user):
        """Return tuple (status, request_obj) relative to other_user."""
        if not other_user or not other_user.is_authenticated or other_user == self.user:
            return ('self', None)
        req = ConnectionRequest.objects.filter(
            Q(sender=self.user, receiver=other_user) | Q(sender=other_user, receiver=self.user)
        ).first()
        if not req:
            return ('none', None)
        if req.status == 'accepted':
            return ('connected', req)
        if req.status == 'pending':
            if req.sender == other_user:
                return ('pending_sent', req)
            return ('pending_received', req)
        return ('rejected', req)


class ConnectionRequest(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    ]

    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_requests')
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_requests')
    note = models.CharField(max_length=280, blank=True)
    status = models.CharField(max_length=16, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('sender', 'receiver')
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.sender.username} -> {self.receiver.username} ({self.status})"


class Vacancy(models.Model):
    JOB_TYPE_CHOICES = [
        ('full_time', 'Full-Time'),
        ('internship', 'Internship'),
        ('referral', 'Referral Drive'),
    ]

    posted_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='vacancies')
    title = models.CharField(max_length=150)
    company = models.CharField(max_length=120)
    location = models.CharField(max_length=120)
    job_type = models.CharField(max_length=20, choices=JOB_TYPE_CHOICES, default='full_time')
    compensation = models.CharField(max_length=80, blank=True)
    eligible_batches = models.CharField(max_length=80, blank=True)
    skills_required = models.CharField(max_length=250, blank=True)
    description = models.TextField()
    apply_url = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Vacancies'

    def __str__(self):
        return f"{self.title} at {self.company} ({self.location})"

    @property
    def skills_list(self):
        return [s.strip() for s in self.skills_required.split(',') if s.strip()]


class Message(models.Model):
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_messages')
    vacancy = models.ForeignKey(
        Vacancy, on_delete=models.SET_NULL, null=True, blank=True, related_name='inquiries'
    )
    body = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"{self.sender.username} -> {self.receiver.username}: {self.body[:32]}"

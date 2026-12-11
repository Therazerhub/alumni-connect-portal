from django.contrib import admin
from .models import ConnectionRequest, Message, Profile, Vacancy


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'role', 'batch_year', 'designation', 'company', 'location', 'open_to_referrals')
    list_filter = ('role', 'batch_year', 'open_to_referrals', 'location')
    search_fields = ('full_name', 'company', 'designation', 'location', 'skills')


@admin.register(ConnectionRequest)
class ConnectionRequestAdmin(admin.ModelAdmin):
    list_display = ('sender', 'receiver', 'status', 'created_at')
    list_filter = ('status',)


@admin.register(Vacancy)
class VacancyAdmin(admin.ModelAdmin):
    list_display = ('title', 'company', 'location', 'job_type', 'posted_by', 'is_active', 'created_at')
    list_filter = ('job_type', 'is_active', 'location')
    search_fields = ('title', 'company', 'location', 'skills_required')


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('sender', 'receiver', 'vacancy', 'is_read', 'created_at')
    list_filter = ('is_read',)

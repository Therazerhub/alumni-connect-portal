from django import forms
from django.contrib.auth.models import User
from .models import Profile, Vacancy


class RegisterForm(forms.Form):
    username = forms.CharField(max_length=50)
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput, min_length=6)
    full_name = forms.CharField(max_length=120)
    role = forms.ChoiceField(choices=Profile.ROLE_CHOICES)
    batch_year = forms.IntegerField(min_value=1990, max_value=2032, initial=2025)
    department = forms.CharField(max_length=100, initial='Computer Science')
    company = forms.CharField(max_length=120, required=False)
    designation = forms.CharField(max_length=120, required=False)
    location = forms.CharField(max_length=120, required=False)
    skills = forms.CharField(max_length=250, required=False)

    def clean_username(self):
        username = self.cleaned_data['username'].strip().lower()
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError('That username is already taken.')
        return username


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = [
            'full_name', 'role', 'batch_year', 'department',
            'company', 'designation', 'location', 'skills',
            'bio', 'linkedin_url', 'github_url', 'avatar', 'open_to_referrals',
        ]
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 3}),
        }


class VacancyForm(forms.ModelForm):
    class Meta:
        model = Vacancy
        fields = [
            'title', 'company', 'location', 'job_type',
            'compensation', 'eligible_batches', 'skills_required',
            'description', 'apply_url',
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

from django.contrib import messages as django_messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import ProfileForm, RegisterForm, VacancyForm
from .models import ConnectionRequest, Message, Profile, Vacancy


def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    alumni_count = Profile.objects.filter(role='alumni').count()
    student_count = Profile.objects.filter(role='student').count()
    vacancy_count = Vacancy.objects.filter(is_active=True).count()
    connection_count = ConnectionRequest.objects.filter(status='accepted').count()
    featured_alumni = Profile.objects.filter(role='alumni').select_related('user')[:6]
    featured_vacancies = Vacancy.objects.filter(is_active=True).select_related('posted_by__profile')[:4]
    return render(request, 'portal/home.html', {
        'alumni_count': alumni_count,
        'student_count': student_count,
        'vacancy_count': vacancy_count,
        'connection_count': connection_count,
        'featured_alumni': featured_alumni,
        'featured_vacancies': featured_vacancies,
    })


def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = User.objects.create_user(
                username=cd['username'],
                email=cd['email'],
                password=cd['password'],
            )
            Profile.objects.create(
                user=user,
                role=cd['role'],
                full_name=cd['full_name'],
                batch_year=cd['batch_year'],
                department=cd['department'],
                company=cd['company'],
                designation=cd['designation'],
                location=cd['location'],
                skills=cd['skills'],
            )
            login(request, user)
            django_messages.success(request, f"Welcome to AlumniConnect, {cd['full_name']}!")
            return redirect('dashboard')
    else:
        form = RegisterForm()
    return render(request, 'portal/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    error = None
    if request.method == 'POST':
        demo_username = request.POST.get('demo_username')
        if demo_username:
            user = User.objects.filter(username=demo_username).first()
            if user:
                login(request, user)
                return redirect('dashboard')
            error = 'Demo account not found. Run populate_demo.py first.'
        else:
            username = request.POST.get('username', '').strip()
            password = request.POST.get('password', '')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect(request.GET.get('next') or 'dashboard')
            error = 'Invalid username or password.'
    return render(request, 'portal/login.html', {'error': error})


def logout_view(request):
    logout(request)
    return redirect('home')


@login_required
def dashboard(request):
    profile = request.user.profile
    incoming_requests = ConnectionRequest.objects.filter(
        receiver=request.user, status='pending'
    ).select_related('sender__profile')[:5]
    connected_count = ConnectionRequest.objects.filter(
        Q(sender=request.user) | Q(receiver=request.user),
        status='accepted',
    ).count()
    recent_vacancies = Vacancy.objects.filter(is_active=True).select_related('posted_by__profile')[:4]
    top_alumni = Profile.objects.filter(role='alumni').exclude(user=request.user).select_related('user')[:4]

    alumni_cards = []
    for alum in top_alumni:
        status, req_obj = alum.connection_status_with(request.user)
        alumni_cards.append({'profile': alum, 'conn_status': status, 'conn_req': req_obj})

    return render(request, 'portal/dashboard.html', {
        'profile': profile,
        'incoming_requests': incoming_requests,
        'connected_count': connected_count,
        'recent_vacancies': recent_vacancies,
        'alumni_cards': alumni_cards,
        'total_alumni': Profile.objects.filter(role='alumni').count(),
        'total_vacancies': Vacancy.objects.filter(is_active=True).count(),
    })


@login_required
def directory(request):
    q = request.GET.get('q', '').strip()
    designation = request.GET.get('designation', '').strip()
    location = request.GET.get('location', '').strip()
    company = request.GET.get('company', '').strip()
    role = request.GET.get('role', '').strip()
    referrals_only = request.GET.get('referrals') == '1'

    qs = Profile.objects.exclude(user=request.user).select_related('user')

    if q:
        qs = qs.filter(
            Q(full_name__icontains=q)
            | Q(skills__icontains=q)
            | Q(department__icontains=q)
            | Q(company__icontains=q)
            | Q(designation__icontains=q)
            | Q(location__icontains=q)
        )
    if designation:
        qs = qs.filter(designation__icontains=designation)
    if location:
        qs = qs.filter(location__icontains=location)
    if company:
        qs = qs.filter(company__icontains=company)
    if role in ('student', 'alumni'):
        qs = qs.filter(role=role)
    if referrals_only:
        qs = qs.filter(open_to_referrals=True, role='alumni')

    # Distinct quick-filter options for clean dropdown/pills
    all_alumni = Profile.objects.exclude(user=request.user)
    locations = sorted({p.location for p in all_alumni if p.location})
    companies = sorted({p.company for p in all_alumni if p.company})
    designations = sorted({p.designation for p in all_alumni if p.designation})

    cards = []
    for prof in qs:
        status, req_obj = prof.connection_status_with(request.user)
        cards.append({'profile': prof, 'conn_status': status, 'conn_req': req_obj})

    return render(request, 'portal/directory.html', {
        'cards': cards,
        'q': q,
        'designation': designation,
        'location': location,
        'company': company,
        'role': role,
        'referrals_only': referrals_only,
        'locations': locations,
        'companies': companies,
        'designations': designations,
    })


@login_required
def profile_detail(request, username):
    target_user = get_object_or_404(User, username=username)
    profile = get_object_or_404(Profile, user=target_user)
    conn_status, conn_req = profile.connection_status_with(request.user)
    posted_vacancies = Vacancy.objects.filter(posted_by=target_user, is_active=True)
    return render(request, 'portal/profile_detail.html', {
        'profile': profile,
        'conn_status': conn_status,
        'conn_req': conn_req,
        'posted_vacancies': posted_vacancies,
    })


@login_required
def profile_edit(request):
    profile = request.user.profile
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            django_messages.success(request, 'Profile updated.')
            return redirect('profile_detail', username=request.user.username)
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'portal/profile_edit.html', {'form': form, 'profile': profile})


@login_required
def connections_view(request):
    incoming = ConnectionRequest.objects.filter(
        receiver=request.user, status='pending'
    ).select_related('sender__profile')
    outgoing = ConnectionRequest.objects.filter(
        sender=request.user, status='pending'
    ).select_related('receiver__profile')
    accepted_reqs = ConnectionRequest.objects.filter(
        Q(sender=request.user) | Q(receiver=request.user),
        status='accepted',
    ).select_related('sender__profile', 'receiver__profile')

    network = []
    for req in accepted_reqs:
        peer = req.receiver if req.sender == request.user else req.sender
        network.append({'user': peer, 'profile': peer.profile, 'since': req.updated_at})

    return render(request, 'portal/connections.html', {
        'incoming': incoming,
        'outgoing': outgoing,
        'network': network,
    })


@login_required
@require_POST
def send_connection(request, username):
    receiver = get_object_or_404(User, username=username)
    if receiver == request.user:
        return redirect('directory')
    existing = ConnectionRequest.objects.filter(
        Q(sender=request.user, receiver=receiver) | Q(sender=receiver, receiver=request.user)
    ).first()
    if existing:
        if existing.status == 'rejected':
            existing.sender = request.user
            existing.receiver = receiver
            existing.status = 'pending'
            existing.note = request.POST.get('note', '').strip()[:280]
            existing.save()
            django_messages.success(request, f"Connection request sent to {receiver.profile.full_name}.")
    else:
        ConnectionRequest.objects.create(
            sender=request.user,
            receiver=receiver,
            note=request.POST.get('note', '').strip()[:280],
        )
        django_messages.success(request, f"Connection request sent to {receiver.profile.full_name}.")
    return redirect(request.POST.get('next') or request.META.get('HTTP_REFERER') or 'directory')


@login_required
@require_POST
def respond_connection(request, req_id, action):
    conn_req = get_object_or_404(ConnectionRequest, id=req_id)
    if action == 'accept' and conn_req.receiver == request.user:
        conn_req.status = 'accepted'
        conn_req.save()
        django_messages.success(request, f"You are now connected with {conn_req.sender.profile.full_name}.")
    elif action == 'reject' and conn_req.receiver == request.user:
        conn_req.status = 'rejected'
        conn_req.save()
        django_messages.info(request, 'Connection request declined.')
    elif action == 'withdraw' and conn_req.sender == request.user and conn_req.status == 'pending':
        conn_req.delete()
        django_messages.info(request, 'Connection request withdrawn.')
    return redirect(request.META.get('HTTP_REFERER') or 'connections')


@login_required
def vacancies_list(request):
    q = request.GET.get('q', '').strip()
    designation = request.GET.get('designation', '').strip()
    location = request.GET.get('location', '').strip()
    company = request.GET.get('company', '').strip()
    job_type = request.GET.get('job_type', '').strip()

    qs = Vacancy.objects.filter(is_active=True).select_related('posted_by__profile')
    if q:
        qs = qs.filter(
            Q(title__icontains=q)
            | Q(company__icontains=q)
            | Q(location__icontains=q)
            | Q(skills_required__icontains=q)
            | Q(description__icontains=q)
        )
    if designation:
        qs = qs.filter(title__icontains=designation)
    if location:
        qs = qs.filter(location__icontains=location)
    if company:
        qs = qs.filter(company__icontains=company)
    if job_type in ('full_time', 'internship', 'referral'):
        qs = qs.filter(job_type=job_type)

    all_active = Vacancy.objects.filter(is_active=True)
    locations = sorted({v.location for v in all_active if v.location})
    companies = sorted({v.company for v in all_active if v.company})

    return render(request, 'portal/vacancies.html', {
        'vacancies': qs,
        'q': q,
        'designation': designation,
        'location': location,
        'company': company,
        'job_type': job_type,
        'locations': locations,
        'companies': companies,
    })


@login_required
def vacancy_create(request):
    if request.method == 'POST':
        form = VacancyForm(request.POST)
        if form.is_valid():
            vacancy = form.save(commit=False)
            vacancy.posted_by = request.user
            vacancy.save()
            django_messages.success(request, 'Vacancy posted to the placement board.')
            return redirect('vacancies')
    else:
        form = VacancyForm(initial={
            'company': request.user.profile.company,
            'location': request.user.profile.location,
        })
    return render(request, 'portal/vacancy_form.html', {'form': form})


@login_required
@require_POST
def vacancy_toggle(request, vacancy_id):
    vacancy = get_object_or_404(Vacancy, id=vacancy_id, posted_by=request.user)
    vacancy.is_active = not vacancy.is_active
    vacancy.save()
    django_messages.info(request, 'Vacancy status updated.')
    return redirect('vacancies')


def _get_conversation_peers(user):
    msgs = Message.objects.filter(
        Q(sender=user) | Q(receiver=user)
    ).select_related('sender__profile', 'receiver__profile').order_by('-created_at')
    seen = set()
    threads = []
    for m in msgs:
        peer = m.receiver if m.sender == user else m.sender
        if peer.id not in seen:
            seen.add(peer.id)
            unread = Message.objects.filter(sender=peer, receiver=user, is_read=False).count()
            threads.append({
                'peer': peer,
                'profile': peer.profile,
                'last_message': m,
                'unread': unread,
            })
    return threads


@login_required
def messages_inbox(request):
    threads = _get_conversation_peers(request.user)
    if threads:
        return redirect('messages_thread', username=threads[0]['peer'].username)
    # Suggest connected peers or alumni to start a chat
    suggested = Profile.objects.exclude(user=request.user).select_related('user')[:6]
    return render(request, 'portal/messages.html', {
        'threads': threads,
        'active_peer': None,
        'chat_messages': [],
        'suggested': suggested,
    })


@login_required
def messages_thread(request, username):
    active_peer = get_object_or_404(User, username=username)
    if active_peer == request.user:
        return redirect('messages_inbox')

    vacancy_id = request.GET.get('vacancy') or request.POST.get('vacancy_id')
    context_vacancy = None
    if vacancy_id:
        context_vacancy = Vacancy.objects.filter(id=vacancy_id).first()

    if request.method == 'POST':
        body = request.POST.get('body', '').strip()
        if body:
            Message.objects.create(
                sender=request.user,
                receiver=active_peer,
                vacancy=context_vacancy,
                body=body,
            )
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'ok': True})
            return redirect('messages_thread', username=active_peer.username)

    Message.objects.filter(sender=active_peer, receiver=request.user, is_read=False).update(is_read=True)

    chat_messages = Message.objects.filter(
        Q(sender=request.user, receiver=active_peer)
        | Q(sender=active_peer, receiver=request.user)
    ).select_related('sender__profile', 'vacancy')

    threads = _get_conversation_peers(request.user)
    conn_status, _ = active_peer.profile.connection_status_with(request.user)

    return render(request, 'portal/messages.html', {
        'threads': threads,
        'active_peer': active_peer,
        'active_profile': active_peer.profile,
        'chat_messages': chat_messages,
        'context_vacancy': context_vacancy,
        'conn_status': conn_status,
    })


@login_required
def messages_poll(request, username):
    active_peer = get_object_or_404(User, username=username)
    after_id = int(request.GET.get('after', 0) or 0)
    new_msgs = Message.objects.filter(
        Q(sender=request.user, receiver=active_peer)
        | Q(sender=active_peer, receiver=request.user),
        id__gt=after_id,
    ).select_related('sender', 'vacancy')

    Message.objects.filter(sender=active_peer, receiver=request.user, is_read=False).update(is_read=True)

    payload = []
    for m in new_msgs:
        payload.append({
            'id': m.id,
            'is_mine': m.sender_id == request.user.id,
            'body': m.body,
            'time': m.created_at.strftime('%I:%M %p'),
            'vacancy_title': f"{m.vacancy.title} · {m.vacancy.company}" if m.vacancy else None,
        })
    return JsonResponse({'messages': payload})

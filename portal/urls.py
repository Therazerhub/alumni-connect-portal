from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('directory/', views.directory, name='directory'),
    path('profile/edit/', views.profile_edit, name='profile_edit'),
    path('profile/<str:username>/', views.profile_detail, name='profile_detail'),
    path('connections/', views.connections_view, name='connections'),
    path('connections/send/<str:username>/', views.send_connection, name='send_connection'),
    path('connections/respond/<int:req_id>/<str:action>/', views.respond_connection, name='respond_connection'),
    path('vacancies/', views.vacancies_list, name='vacancies'),
    path('vacancies/new/', views.vacancy_create, name='vacancy_create'),
    path('vacancies/<int:vacancy_id>/toggle/', views.vacancy_toggle, name='vacancy_toggle'),
    path('messages/', views.messages_inbox, name='messages_inbox'),
    path('messages/<str:username>/', views.messages_thread, name='messages_thread'),
    path('messages/<str:username>/poll/', views.messages_poll, name='messages_poll'),
]

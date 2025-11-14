from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'assessment'

urlpatterns = [
    path('', views.home, name='home'),
    path('assessment/', views.assessment, name='assessment'),
    path('submit/', views.submit_assessment, name='submit'),
    path('results/<str:session_id>/', views.results, name='results'),
    path('support/', views.support_resources, name='support'),
    path('privacy/', views.privacy, name='privacy'),
    path('download/<str:session_id>/', views.download_report, name='download_report'),
    # Auth
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='assessment:home'), name='logout'),
    path('signup/', views.signup, name='signup'),
    path('profile/', views.profile, name='profile'),
    path('profile/edit/', views.profile_edit, name='profile_edit'),
    path('password/change/', auth_views.PasswordChangeView.as_view(template_name='registration/password_change_form.html', success_url='/password/change/done/'), name='password_change'),
    path('password/change/done/', auth_views.PasswordChangeDoneView.as_view(template_name='registration/password_change_done.html'), name='password_change_done'),
]


from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
# urls.py
from django.urls import path


urlpatterns = [
    # Prescription URLs
    path('notifications/', views.notifications, name='notifications'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('change_language/', views.change_language, name='change_language'),
    path('login/', auth_views.LoginView.as_view(template_name='hospital_app/login.html'), name='login'),
    path('logout/', views.logout_view, name='logout'),
]


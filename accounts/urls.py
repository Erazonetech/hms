from . import views
from django.urls import path


urlpatterns = [
    # Prescription URLs
    path('notifications/', views.notifications, name='notifications'),
    path('', views.dashboard, name='dashboard'),
    path('change_language/', views.change_language, name='change_language'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]


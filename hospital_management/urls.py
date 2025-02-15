from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('hospital_app.urls')),
    path('accounts/', include('accounts.urls')),
    path('finance/', include('finance.urls')),
    path('registrar/', include('registrar.urls')),
]


from django.urls import path
from . import views
# urls.py
from django.urls import path


urlpatterns = [
    # Prescription URLs
   path('triage/', views.triage_dashboard, name='triage'),
   path('doctor/', views.doctor_dashboard, name='doctor_dashboard'),
   path('update_visit/<int:visit_id>', views.update_visit_by_doctor, name='update_visit'),
   path('fill_triage/<int:triage_id>', views.fill_triage, name='fill_triage'),
   path('add_system_exam/<int:visit_id>', views.add_system_exam, name='add_system_exam'),
   path('assign_to_ward/<int:visit_id>', views.assign_to_ward, name='assign_to_ward')
]


from .models import TriageRecord, Visit, SystemExamination
from django import forms

class SystemExamForm(forms.ModelForm):
    class Meta:
        model = SystemExamination
        fields = ['visit', 'heent', 'lungs', 'cardiovascular', 'gastrointestinal',
                  'genitourinary', 'musculoskeletal', 'neurological']
        
class TriageForm(forms.ModelForm):
    class Meta:
        model = TriageRecord
        fields = ['blood_pressure', 'pulse_rate', 'respiratory_rate',
                  'temperature', 'weight', 'height', 'oxygen_saturation']



class VisitForm(forms.ModelForm):
    class Meta:
        model = Visit
        fields = [
            'chief_complaint', 'urgency', 'history_of_present_illness',
            'physical_examination', 'investigations', 'management_plan',
            'clinical_diagnosis', 'treatment_plan', 'advice',
            'next_appointment_date', 'assigned_ward', 'status'
        ]
        widgets = {
            'chief_complaint': forms.Textarea(attrs={'rows': 3}),
            'history_of_present_illness': forms.Textarea(attrs={'rows': 3}),
            'physical_examination': forms.Textarea(attrs={'rows': 3}),
            'investigations': forms.Textarea(attrs={'rows': 3}),
            'management_plan': forms.Textarea(attrs={'rows': 3}),
            'clinical_diagnosis': forms.Textarea(attrs={'rows': 3}),
            'treatment_plan': forms.Textarea(attrs={'rows': 3}),
            'advice': forms.Textarea(attrs={'rows': 3}),
            'next_appointment_date': forms.DateInput(attrs={'type': 'date'}),
        }
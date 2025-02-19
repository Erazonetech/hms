from .models import TriageRecord, Visit, SystemExamination, LabTestRequest, LabTest, LabTestResult
from django import forms

class LabTestRequestForm(forms.ModelForm):
    """Form for doctors to request lab tests."""
    tests = forms.ModelMultipleChoiceField(
        queryset=LabTest.objects.all(),
        widget=forms.SelectMultiple,  # Dropdown with multi-select functionality
        required=True,
        label="Select Tests",  # Label for the dropdown
    )

    class Meta:
        model = LabTestRequest
        fields = ['visit', 'tests', 'notes']
        widgets = {
            'visit': forms.HiddenInput(),  # Auto-fill visit ID
            'notes': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Additional instructions (optional)'}),
        }


class LabTestResultForm(forms.ModelForm):
    """Form for lab technicians to enter test results."""
    
    class Meta:
        model = LabTestResult
        fields = ['result_value', 'result_file', 'is_retest']
        widgets = {
             # Auto-fill test ID
            'result_value': forms.TextInput(attrs={'placeholder': 'Enter test result'}),
            'result_file': forms.ClearableFileInput(),
        }



class SystemExamForm(forms.ModelForm):
    class Meta:
        model = SystemExamination
        fields = ['heent', 'lungs', 'cardiovascular', 'gastrointestinal',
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
            'chief_complaint', 'history_of_present_illness', 'physical_examination', 'investigations', 'management_plan',
            'clinical_diagnosis', 'treatment_plan', 'advice',
            'next_appointment_date'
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



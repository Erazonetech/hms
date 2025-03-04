from django import forms
from .models import Patient, Address
from bootstrap5.widgets import RadioSelectButtonGroup

from .models import Zone, Woreda

class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = ['region', 'zone', 'woreda', 'kebele', 'ketena', 'house_no']
        
        widgets = {
            'region': forms.Select(attrs={'class': 'form-control', 'id': 'region', 'placeholder': "---choose region---"}),
            'kebele': forms.TextInput(attrs={'class': 'form-control'}),
            'ketena': forms.TextInput(attrs={'class': 'form-control'}),
            'house_no': forms.TextInput(attrs={'class': 'form-control'}),
            'zone': forms.Select(attrs={'class': 'form-control', 'id': 'id_zone', 'disabled': 'disabled'}),
            'woreda': forms.Select(attrs={'class': 'form-control', 'id': 'id_woreda', 'disabled': 'disabled'}),
        }
    

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['first_name', 'middle_name', 'last_name', 'dob', 'gender', 'phone', 'national_id']
        
        widgets = {
            'gender': RadioSelectButtonGroup,  # Custom widget for gender
            'dob': forms.DateInput(attrs={'type': 'date', 'class': 'form-control', 'id': 'dob'}),  # Date Picker for DOB
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter First Name'}),  # Text Input for First Name
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Your Phone'}),
            'national_id': forms.TextInput(attrs={'class': 'form-control'}),
            'middle_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Middle Name'}),  # Text Input for Middle Name
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Last Name'}),  # Text Input for Last Name
        }

    # Validation for fields
    def clean_first_name(self):
        first_name = self.cleaned_data.get('first_name')
        if not first_name:
            raise forms.ValidationError('First Name is required.')
        return first_name

    def clean_middle_name(self):
        middle_name = self.cleaned_data.get('middle_name')
        return middle_name  # You can add validation if needed (e.g., optional field)

    def clean_last_name(self):
        last_name = self.cleaned_data.get('last_name')
        if not last_name:
            raise forms.ValidationError('Last Name is required.')
        return last_name

    def clean_dob(self):
        dob = self.cleaned_data.get('dob')
        if dob:
            if dob > datetime.date.today():
                raise forms.ValidationError('Date of birth cannot be in the future.')
        return dob

    def clean_gender(self):
        gender = self.cleaned_data.get('gender')
        if not gender:
            raise forms.ValidationError('Gender is required.')
        return gender

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if not phone or len(phone) < 10:
            raise forms.ValidationError('Phone number must be at least 10 digits.')
        return phone

    def clean_national_id(self):
        national_id = self.cleaned_data.get('national_id')
        if not national_id or len(national_id) < 12:
            raise forms.ValidationError('National ID must be at least 12 digits.')
        return national_id


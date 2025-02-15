from django import forms
from .models import Patient, Address

class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = ['region', 'zone', 'woreda', 'kebele', 'ketena', 'house_no']
        widgets = {
            'region': forms.TextInput(attrs={'class': 'w-full border-gray-300 rounded-lg shadow-sm p-2'}),
            'zone': forms.TextInput(attrs={'class': 'w-full border-gray-300 rounded-lg shadow-sm p-2'}),
            'woreda': forms.TextInput(attrs={'class': 'w-full border-gray-300 rounded-lg shadow-sm p-2'}),
            'kebele': forms.TextInput(attrs={'class': 'w-full border-gray-300 rounded-lg shadow-sm p-2'}),
            'ketena': forms.TextInput(attrs={'class': 'w-full border-gray-300 rounded-lg shadow-sm p-2'}),
            'house_no': forms.TextInput(attrs={'class': 'w-full border-gray-300 rounded-lg shadow-sm p-2'}),
        }

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['first_name', 'middle_name', 'last_name', 'dob', 'gender', 'phone', 'national_id']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'w-full border-gray-300 rounded-lg shadow-sm p-2'}),
            'middle_name': forms.TextInput(attrs={'class': 'w-full border-gray-300 rounded-lg shadow-sm p-2'}),
            'last_name': forms.TextInput(attrs={'class': 'w-full border-gray-300 rounded-lg shadow-sm p-2'}),
            'dob': forms.DateInput(attrs={'class': 'w-full border-gray-300 rounded-lg shadow-sm p-2', 'type': 'date'}),
            'gender': forms.Select(attrs={'class': 'w-full border-gray-300 rounded-lg shadow-sm p-2'}),
            'phone': forms.TextInput(attrs={'class': 'w-full border-gray-300 rounded-lg shadow-sm p-2'}),
            'national_id': forms.TextInput(attrs={'class': 'w-full border-gray-300 rounded-lg shadow-sm p-2'}),
        }

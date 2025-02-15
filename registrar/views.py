from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Patient
from finance.models import Organization, Service, Payment
from .forms import PatientForm, AddressForm
from hospital_app.models import Visit, TriageRecord
from django.contrib import messages

@login_required
def receptionist_dashboard(request):
    search_query = request.GET.get('search', '')
    org_filter = request.GET.get('organization', '')

    
    patients = Patient.objects.all()
    if search_query:
        patients = patients.filter(
            first_name__icontains=search_query
        ) | patients.filter(last_name__icontains=search_query) | patients.filter(phone__icontains=search_query)

    if org_filter:
        patients = patients.filter(organization__id=org_filter)

    organizations = Organization.objects.all()
    patients = patients.order_by('-id')[:5]
    return render(request, 'receptionist.html', {
        'patients': patients,
        'organizations': organizations,
        'search_query': search_query,
        'selected_org': org_filter
    })


def add_patient(request):
    if request.method == 'POST':
        patient_form = PatientForm(request.POST)
        address_form = AddressForm(request.POST)
        
        if patient_form.is_valid() and address_form.is_valid():
            address = address_form.save()
            patient = patient_form.save(commit=False)
            patient.address = address
            patient.save()
            messages.success(request, "Patient registered successfully!")
            return redirect('receptionist_dashboard')

    else:
        patient_form = PatientForm()
        address_form = AddressForm()

    return render(request, 'patient_form.html', {
        'patient_form': patient_form,
        'address_form': address_form
    })

def edit_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    address = patient.address

    if request.method == 'POST':
        patient_form = PatientForm(request.POST, instance=patient)
        address_form = AddressForm(request.POST, instance=address)

        if patient_form.is_valid() and address_form.is_valid():
            address_form.save()
            patient_form.save()
            messages.success(request, "Patient updated successfully!")
            return redirect('receptionist_dashboard')

    else:
        patient_form = PatientForm(instance=patient)
        address_form = AddressForm(instance=address)

    return render(request, 'patient_form.html', {
        'patient_form': patient_form,
        'address_form': address_form,
        'patient': patient
    })

@login_required
def view_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    triage_info = TriageRecord.objects.filter(visit__patient=patient).order_by('-created_at').first()
    return render(request, 'patient_detail.html', {'patient': patient, 'triage_info': triage_info})


@login_required
def add_visit(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    
    # Step 1: Create Visit object
    visit = Visit.objects.create(patient=patient)
    
    # Step 2: Create Payment for Registration
    registration_service, _ = Service.objects.get_or_create(name="Registration", defaults={"price": 50})
    Payment.objects.create(visitor=visit, service=registration_service, amount=registration_service.price, status="PENDING")

    messages.success(request, f"Patient {patient.first_name} added to visit. Payment pending.")
    return redirect('receptionist_dashboard')
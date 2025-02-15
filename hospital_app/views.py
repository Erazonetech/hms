from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .helper import calculate_bmi
from .models import SystemExamination, Visit, TriageRecord
from .forms import SystemExamForm, TriageForm, VisitForm
from django.contrib import messages

@login_required
def doctor_dashboard(request):
    # add vital sign data suggesions
    visits = Visit.objects.filter(is_active = False, status = 'ward_transfer', assigned_ward=request.user.department).distinct()
    return render(request, 'doctor_dashboard.html', {'visits': visits})
@login_required
def update_visit_by_doctor(request, visit_id):
    visit = get_object_or_404(Visit, pk=visit_id)
    form = VisitForm(instance=visit)
    if request.method == 'POST':
        if form.is_valid:
            form.save()
            messages.success(request, "Visit details Updated.")
            redirect('doctor_dashboard')
    return render(request, 'visit_form.html', {'form': form})


@login_required
def add_system_exam(request, visit_id):
    visit = get_object_or_404(Visit, pk=visit_id)
    system_exam = SystemExamination.objects.filter(visit__id=visit_id).first()
    if system_exam:
        form = SystemExamForm(instance=system_exam)
    else:
        system_exam = SystemExamination.objects.create(visit=visit)
        form = SystemExamForm(instance=system_exam)
    if request.method == 'POST':
        if form.is_valid:
            sys_exam = form.save(commit=False)
            sys_exam.visit = visit
            sys_exam.save()
            messages.success(request, "System Exam details Updated.")
            redirect('doctor_dashboard')
    return render(request, 'system_exam_form.html', {'form': form})

@login_required
def triage_dashboard(request):
    queued_patients = TriageRecord.objects.filter(visit__status='triage', status='pending')
    patients_to_ward = TriageRecord.objects.filter(visit__status='triage', status='completed')
    return render(request, 'triage_dashboard.html', {"queued_patients": queued_patients, 'patients_to_ward': patients_to_ward})

@login_required
def fill_triage(request, triage_id):
    triage = get_object_or_404(TriageRecord, pk=triage_id)
    form = TriageForm(instance=triage)

    if request.method == "POST":
        form = TriageForm(request.POST, instance=triage)
        visit = get_object_or_404(Visit, pk=triage.visit.id)

        if form.is_valid():
            # Get height and weight from the form data
            height = form.cleaned_data.get('height')
            weight = form.cleaned_data.get('weight')

            # Calculate BMI
            bmi = calculate_bmi(weight, height)

            # Save the calculated BMI into the triage instance
            triage.bmi = bmi
            triage.status = 'completed'

            # Save the triage form with updated BMI
            form.save()
        
            # Success message
            messages.success(request, "Triage details submitted. Patient is now ready for doctor.")
            return redirect('triage')  # Redirect after success

    return render(request, 'fill_triage.html', {"form": form})

@login_required
def assign_to_ward(request, visit_id):
    visit = get_object_or_404(Visit, id=visit_id)
    if request.method == 'POST':
        visit.assigned_ward = request.POST.get('ward')
        visit.urgency = request.POST.get('urgency')
        visit.status = 'ward_transfer'

        visit.save()

        messages.success(request, "Patient is now ready for doctor.")
        return redirect('triage')

    return render(request, 'assign_to_ward.html', {"visit": visit})




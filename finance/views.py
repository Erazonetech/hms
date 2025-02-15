from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Payment
from hospital_app.models import TriageRecord, Visit
from django.contrib import messages

@login_required
def cashier_dashboard(request):
    if request.user.role != "cashier":
        messages.error(request, "Unauthorized Access!")
        return redirect('dashboard')

    pending_payments = Payment.objects.filter(status="PENDING")
    return render(request, 'cashier_dashboard.html', {"pending_payments": pending_payments})

@login_required
def process_payment(request, payment_id):
    if request.user.role != "cashier":
        messages.error(request, "Unauthorized Access!")
        return redirect('dashboard')

    payment = get_object_or_404(Payment, id=payment_id)
    
    if request.method == "POST":
        payment.status = "COMPLETED"
        payment.save()

        #make the visit object to triage
        visit = Visit.objects.get(id=payment.visitor.id)
        visit.status = 'triage'
        visit.save()
        # Create Triage Queue Entry
        TriageRecord.objects.create(visit=payment.visitor, status="pending")
        
        messages.success(request, f"Payment for {payment.service.name} completed. Patient sent to triage.")
        return redirect('cashier_dashboard')

    return render(request, 'payments/process_payment.html', {'payment': payment})


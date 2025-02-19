from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.db.models import Sum
from reportlab.pdfgen import canvas
from django.http import HttpResponse
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from django import forms
from django.contrib.auth import logout
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import translation
from django.urls import reverse
from django.conf import settings
from django.utils.translation import gettext as _
from .models import Notification
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
	staff = request.user
	if staff.role == 'receptionist':
		return redirect('receptionist_dashboard')
	elif staff.role == 'nurse' :
		return redirect('triage')
	elif staff.role == 'doctor':
		return redirect('doctor_dashboard')
	elif staff.role == 'cashier':
		return redirect('cashier_dashboard')
	elif staff.role == 'lab_technician':
		return redirect('lab_dashboard')

@login_required
def change_language(request):
	pass

@login_required
def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def notifications(request):
    notifications = Notification.objects.filter(recipient=request.user).order_by('-created_at')
    return render(request, 'hospital_app/notifications.html', {'notifications': notifications})

def send_notification(user, message):
    notification = Notification.objects.create(recipient=user, message=message)
    channel_layer = get_channel_layer()
    async_to_sync(channel_layer.group_send)(
        f"user_{user.id}",
        {
            "type": "send_notification",
            "message": message,
        },
    )

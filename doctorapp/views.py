from django.shortcuts import render, redirect
from django.views.decorators.cache import cache_control
from django.shortcuts import get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.core.mail import send_mail
from django.contrib import messages
from doctorapp.models import *

from mainapp.models import *
from adminapp.models import *
from mainapp.models import Appointment

# Ensure the user is logged in before accessing any view
@login_required(login_url='login')  # Adjust 'login' to your login URL path if needed
@cache_control(no_store=True, no_cache=True, must_revalidate=True)
def doctorhome(req):
    return render(req, 'doctorhome.html')


@login_required(login_url='login')  # Adjust 'login' to your login URL path if needed
@cache_control(no_store=True, no_cache=True, must_revalidate=True)
def vpa(req):
    appointments = Appointment.objects.all().order_by('appointment_date', 'appointment_time')
    return render(req, 'vpa.html', {'appointments': appointments})



@cache_control(no_store=True, no_cache=True, must_revalidate=True)
@login_required(login_url='login')
def markaproove(request, id):
    appointment = get_object_or_404(Appointment, id=id)

    # Mark appointment as completed
    appointment.is_completed = True
    appointment.save()

    # Prepare email content
    subject = 'Appointment Confirmation'
    message = f"""
Dear {appointment.name},

Your appointment with Dr. {appointment.doctor.doctor_name} ({appointment.doctor_speciality}) 
has been approved for {appointment.appointment_date} at {appointment.appointment_time}.
Thank you for choosing MediConnect!
"""
    recipient = appointment.email
    try:
        send_mail(
            subject=subject,
            message=message,
            from_email='mediconnect7781@gmail.com',  # Your Gmail address here
            recipient_list=[recipient],
            fail_silently=False,
        )
        messages.success(request, f"Appointment approved and email sent to {recipient}.")
    except Exception as e:
        messages.warning(request, "Appointment approved, but email failed to send.")
    return redirect('doctorapp:vpa')
    

@login_required(login_url='login')  # Adjust 'login' to your login URL path if needed
@cache_control(no_store=True, no_cache=True, must_revalidate=True)
def deleteappointment(request, id):
    appointment = get_object_or_404(Appointment, id=id)
    appointment.delete()
    return redirect('doctorapp:vpa')


@login_required(login_url='login') 
@cache_control(no_store=True, no_cache=True, must_revalidate=True)
def doctorlogout(req):
    req.session.flush()
    return redirect('login')


@cache_control(no_store=True, no_cache=True, must_revalidate=True)
def viewnotifications(request):
    if 'doctor_id' not in request.session:
        return redirect('login')
    notifications = Notification.objects.all().order_by('created_at')
    return render(request, 'viewnotifications.html', {'notifications': notifications})


# def test_email(request):
#     send_mail(
#         'Test Email',
#         'This is a test email from Django.',
#         'mediconnect7781@gmail.com',
#         ['sherrysri54@gmail.com'],
#         fail_silently=False,
#     )
#     messages.success(request, 'Test email sent!')
#     return redirect('doctorapp:vpa')








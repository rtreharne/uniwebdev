from django.conf import settings
from django.contrib import messages
from django.core.mail import EmailMessage
from django.db import connection
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods
from .forms import ContactForm

def home(request):
    return render(request, "portfolio/home.html", {"form": ContactForm()})

@require_http_methods(["POST"])
def contact(request):
    form = ContactForm(request.POST)
    if form.is_valid():
        enquiry = form.save()
        EmailMessage(f"Profile page enquiry: {enquiry.subject}", enquiry.message, settings.DEFAULT_FROM_EMAIL, [settings.CONTACT_NOTIFICATION_EMAIL], reply_to=[enquiry.email]).send(fail_silently=True)
        messages.success(request, "Thank you. Your message has been sent to Robert.")
        return redirect("home")
    return render(request, "portfolio/home.html", {"form": form})

def health(request):
    connection.ensure_connection()
    return JsonResponse({"status": "ok"})


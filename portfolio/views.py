import json
from datetime import date
from urllib.parse import urlencode
from django.conf import settings
from django.contrib import messages
from django.core.mail import EmailMessage
from django.db import connection
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods
from .forms import BookingForm, ContactForm
from .models import Application, MeetingType
from .services import create_meeting

def home(request):
    return render(request, "portfolio/home.html", {"applications": Application.objects.filter(featured=True), "form": ContactForm(), "meeting_types": MeetingType.objects.filter(active=True)})

@require_http_methods(["POST"])
def contact(request):
    form = ContactForm(request.POST)
    if form.is_valid():
        enquiry = form.save()
        EmailMessage(f"UniWebDev enquiry: {enquiry.subject}", enquiry.message, settings.DEFAULT_FROM_EMAIL, [settings.CONTACT_NOTIFICATION_EMAIL], reply_to=[enquiry.email]).send(fail_silently=True)
        messages.success(request, "Thank you. Your message has been sent.")
        return redirect("home")
    return render(request, "portfolio/home.html", {"applications": Application.objects.filter(featured=True), "form": form, "meeting_types": MeetingType.objects.filter(active=True)})

def book(request):
    return render(request, "portfolio/booking.html", {"connected": bool(request.session.get("google_token")), "meeting_types": MeetingType.objects.filter(active=True), "form": BookingForm()})

@require_http_methods(["POST"])
def submit_booking(request):
    form = BookingForm(request.POST)
    if not request.session.get("google_token"):
        messages.error(request, "Connect Google Calendar before booking a meeting.")
    elif form.is_valid():
        booking = form.save()
        try:
            event = create_meeting(request, booking)
        except Exception:
            booking.delete()
            messages.error(request, "That time could not be booked. Please choose another time.")
        else:
            messages.success(request, "Your meeting is booked. Check your email for the Google Meet invitation.")
            return redirect("book")
    return render(request, "portfolio/booking.html", {"connected": True, "meeting_types": MeetingType.objects.filter(active=True), "form": form})

def google_connect(request):
    if not settings.GOOGLE_CLIENT_ID:
        messages.error(request, "Google Calendar booking is not configured yet.")
        return redirect("book")
    from google_auth_oauthlib.flow import Flow
    flow = Flow.from_client_config({"web": {"client_id": settings.GOOGLE_CLIENT_ID, "client_secret": settings.GOOGLE_CLIENT_SECRET, "auth_uri": "https://accounts.google.com/o/oauth2/auth", "token_uri": "https://oauth2.googleapis.com/token"}}, scopes=["https://www.googleapis.com/auth/calendar"], redirect_uri=settings.GOOGLE_REDIRECT_URI)
    return redirect(flow.authorization_url(access_type="offline", include_granted_scopes="true", prompt="consent")[0])

def google_callback(request):
    from google_auth_oauthlib.flow import Flow
    flow = Flow.from_client_config({"web": {"client_id": settings.GOOGLE_CLIENT_ID, "client_secret": settings.GOOGLE_CLIENT_SECRET, "auth_uri": "https://accounts.google.com/o/oauth2/auth", "token_uri": "https://oauth2.googleapis.com/token"}}, scopes=["https://www.googleapis.com/auth/calendar"], redirect_uri=settings.GOOGLE_REDIRECT_URI)
    flow.fetch_token(authorization_response=request.build_absolute_uri())
    request.session["google_token"] = json.loads(flow.credentials.to_json())
    messages.success(request, "Google Calendar is connected.")
    return redirect("book")

def health(request):
    connection.ensure_connection()
    return JsonResponse({"status": "ok"})


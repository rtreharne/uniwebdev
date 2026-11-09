from datetime import datetime, timedelta
from django.conf import settings

def google_credentials(request):
    token = request.session.get("google_token")
    if not token or not settings.GOOGLE_CLIENT_ID or not settings.GOOGLE_CLIENT_SECRET:
        return None
    from google.oauth2.credentials import Credentials
    return Credentials.from_authorized_user_info(token, ["https://www.googleapis.com/auth/calendar"])

def available_slots(request, day):
    creds = google_credentials(request)
    if not creds:
        return []
    from googleapiclient.discovery import build
    start = datetime.combine(day, datetime.min.time()).isoformat() + "Z"
    end = (datetime.combine(day, datetime.max.time())).isoformat() + "Z"
    service = build("calendar", "v3", credentials=creds)
    events = service.events().list(calendarId=settings.GOOGLE_CALENDAR_ID, timeMin=start, timeMax=end, singleEvents=True).execute().get("items", [])
    busy = [(x.get("start", {}).get("dateTime"), x.get("end", {}).get("dateTime")) for x in events]
    slots = []
    cursor = datetime.combine(day, datetime.min.time()).replace(hour=9)
    close = cursor.replace(hour=17)
    while cursor < close:
        finish = cursor + timedelta(minutes=30)
        if not any(s and e and s <= cursor.isoformat() <= e for s, e in busy): slots.append(cursor.strftime("%H:%M"))
        cursor = finish
    return slots

def create_meeting(request, booking):
    creds = google_credentials(request)
    if not creds:
        return None
    from googleapiclient.discovery import build
    service = build("calendar", "v3", credentials=creds)
    end = booking.starts_at + timedelta(minutes=booking.meeting_type.duration_minutes)
    busy = service.freebusy().query(body={"timeMin": booking.starts_at.isoformat(), "timeMax": end.isoformat(), "items": [{"id": settings.GOOGLE_CALENDAR_ID}]}).execute().get("calendars", {}).get(settings.GOOGLE_CALENDAR_ID, {}).get("busy", [])
    if busy:
        raise ValueError("Selected time is already busy")
    event = service.events().insert(calendarId=settings.GOOGLE_CALENDAR_ID, conferenceDataVersion=1, sendUpdates="all", body={"summary": f"UniWebDev — {booking.meeting_type.name}", "description": "Booked via uniwebdev.co.uk", "start": {"dateTime": booking.starts_at.isoformat()}, "end": {"dateTime": end.isoformat()}, "attendees": [{"email": booking.email}], "conferenceData": {"createRequest": {"requestId": f"uniwebdev-{booking.pk}"}}}).execute()
    booking.google_event_id = event.get("id", "")
    booking.meet_url = event.get("hangoutLink", "")
    booking.save(update_fields=["google_event_id", "meet_url"])
    return event


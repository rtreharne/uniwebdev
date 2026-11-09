from django.db import models

class Application(models.Model):
    STATUS = [("live", "Live"), ("demo", "Demo"), ("development", "In development")]
    name = models.CharField(max_length=120)
    slug = models.SlugField(unique=True)
    strapline = models.CharField(max_length=220)
    description = models.TextField()
    benefits = models.JSONField(default=list, blank=True)
    integration = models.CharField(max_length=160, blank=True)
    website_url = models.URLField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS, default="live")
    label = models.CharField(max_length=80, blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    featured = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["sort_order", "name"]

    def __str__(self): return self.name

class SiteSetting(models.Model):
    key = models.CharField(max_length=100, unique=True)
    value = models.TextField(blank=True)
    description = models.CharField(max_length=240, blank=True)

    def __str__(self): return self.key

class ContactEnquiry(models.Model):
    SUBJECTS = [(x, x) for x in ("General enquiry", "Discuss an application", "Build a new educational app", "University partnership", "Assessment and moderation", "Attendance systems", "VLE integration", "Request a demo", "Technical question", "Book a meeting")]
    name = models.CharField(max_length=120)
    organisation = models.CharField(max_length=160, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=40, blank=True)
    subject = models.CharField(max_length=80, choices=SUBJECTS)
    message = models.TextField()
    consent = models.BooleanField()
    created_at = models.DateTimeField(auto_now_add=True)
    handled = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self): return f"{self.subject} — {self.name}"

class MeetingType(models.Model):
    name = models.CharField(max_length=120, default="Introductory conversation")
    duration_minutes = models.PositiveIntegerField(default=30)
    description = models.TextField(blank=True)
    active = models.BooleanField(default=True)

    def __str__(self): return self.name

class Booking(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    meeting_type = models.ForeignKey(MeetingType, on_delete=models.PROTECT)
    starts_at = models.DateTimeField()
    google_event_id = models.CharField(max_length=200, blank=True)
    meet_url = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-starts_at"]

    def __str__(self): return f"{self.meeting_type} — {self.name}"


from django.db import models

class ContactEnquiry(models.Model):
    SUBJECTS = [(x, x) for x in ("General enquiry", "Collaboration", "Trying one of the tools", "Contributing to a project", "Technical question")]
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

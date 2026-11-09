from django.contrib import admin
from .models import Application, Booking, ContactEnquiry, MeetingType, SiteSetting

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("name", "status", "integration", "featured", "sort_order")
    list_editable = ("status", "featured", "sort_order")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name", "strapline", "description")

@admin.register(ContactEnquiry)
class ContactEnquiryAdmin(admin.ModelAdmin):
    list_display = ("created_at", "name", "organisation", "subject", "handled")
    list_filter = ("handled", "subject")
    search_fields = ("name", "email", "organisation", "message")
    readonly_fields = ("created_at",)

admin.site.register(MeetingType)
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("starts_at", "name", "email", "meeting_type", "meet_url")
    readonly_fields = ("created_at", "google_event_id", "meet_url")
admin.site.register(SiteSetting)
admin.site.site_header = "UniWebDev administration"
admin.site.site_title = "UniWebDev admin"


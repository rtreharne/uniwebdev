from django.contrib import admin
from .models import ContactEnquiry

@admin.register(ContactEnquiry)
class ContactEnquiryAdmin(admin.ModelAdmin):
    list_display = ("created_at", "name", "organisation", "subject", "handled")
    list_filter = ("handled", "subject")
    search_fields = ("name", "email", "organisation", "message")
    readonly_fields = ("created_at",)

admin.site.site_header = "UniWebDev administration"
admin.site.site_title = "UniWebDev admin"

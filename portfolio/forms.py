from django import forms
from .models import Booking, ContactEnquiry

class ContactForm(forms.ModelForm):
    website = forms.CharField(required=False, widget=forms.HiddenInput)

    class Meta:
        model = ContactEnquiry
        fields = ["name", "organisation", "email", "phone", "subject", "message", "consent"]
        widgets = {"message": forms.Textarea(attrs={"rows": 5}), "consent": forms.CheckboxInput()}
        labels = {"organisation": "Organisation", "phone": "Phone number (optional)", "consent": "We may use your details to respond to this enquiry."}

    def clean(self):
        cleaned = super().clean()
        if self.data.get("website"):
            raise forms.ValidationError("Your enquiry could not be submitted.")
        if not cleaned.get("consent"):
            self.add_error("consent", "Please provide consent so we can reply.")
        return cleaned

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ["name", "email", "meeting_type", "starts_at"]
        widgets = {"starts_at": forms.DateTimeInput(attrs={"type": "datetime-local"})}


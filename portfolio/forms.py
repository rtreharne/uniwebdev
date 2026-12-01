from django import forms
from .models import ContactEnquiry

class ContactForm(forms.ModelForm):
    website = forms.CharField(required=False, widget=forms.HiddenInput)

    class Meta:
        model = ContactEnquiry
        fields = ["name", "organisation", "email", "phone", "subject", "message", "consent"]
        widgets = {"message": forms.Textarea(attrs={"rows": 5}), "consent": forms.CheckboxInput()}
        labels = {"organisation": "University or organisation", "phone": "Phone number (optional)", "consent": "I may use your details to reply to this message."}

    def clean(self):
        cleaned = super().clean()
        if self.data.get("website"):
            raise forms.ValidationError("Your enquiry could not be submitted.")
        if not cleaned.get("consent"):
            self.add_error("consent", "Please provide consent so I can reply.")
        return cleaned

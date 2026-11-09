from django.test import TestCase
from django.urls import reverse
from portfolio.forms import ContactForm
from portfolio.models import Application, ContactEnquiry

class PortfolioTests(TestCase):
    def test_home_renders(self):
        Application.objects.create(name="Test", slug="test", strapline="Test", description="Test")
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test")

    def test_contact_requires_consent(self):
        form = ContactForm(data={"name":"A", "email":"a@example.com", "subject":"General enquiry", "message":"Hello"})
        self.assertFalse(form.is_valid())
        self.assertIn("consent", form.errors)

    def test_contact_persists(self):
        response = self.client.post(reverse("contact"), {"name":"A", "email":"a@example.com", "subject":"General enquiry", "message":"Hello", "consent":"on"})
        self.assertRedirects(response, reverse("home"))
        self.assertEqual(ContactEnquiry.objects.count(), 1)

    def test_health(self):
        self.assertEqual(self.client.get(reverse("health")).json()["status"], "ok")


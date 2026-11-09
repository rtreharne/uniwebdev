from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("contact/", views.contact, name="contact"),
    path("book/", views.book, name="book"),
    path("book/submit/", views.submit_booking, name="submit_booking"),
    path("google/connect/", views.google_connect, name="google_connect"),
    path("google/callback/", views.google_callback, name="google_callback"),
    path("health/", views.health, name="health"),
]


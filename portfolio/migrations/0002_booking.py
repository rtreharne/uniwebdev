from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    dependencies = [("portfolio", "0001_initial")]
    operations = [migrations.CreateModel(name="Booking", fields=[
        ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
        ("name", models.CharField(max_length=120)), ("email", models.EmailField(max_length=254)),
        ("starts_at", models.DateTimeField()), ("google_event_id", models.CharField(blank=True, max_length=200)),
        ("meet_url", models.URLField(blank=True)), ("created_at", models.DateTimeField(auto_now_add=True)),
        ("meeting_type", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to="portfolio.meetingtype")),
    ], options={"ordering": ["-starts_at"]})]

from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0002_booking")]
    operations = [
        migrations.DeleteModel(name="Booking"),
        migrations.DeleteModel(name="MeetingType"),
        migrations.DeleteModel(name="Application"),
        migrations.DeleteModel(name="SiteSetting"),
    ]

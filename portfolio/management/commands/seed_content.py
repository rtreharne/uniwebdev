from django.core.management.base import BaseCommand
from portfolio.models import Application, MeetingType

class Command(BaseCommand):
    help = "Seed the initial UniWebDev portfolio content"
    def handle(self, *args, **kwargs):
        items = [
            ("miniVLE", "A beautifully lightweight virtual learning environment.", "Open-source, free to use and focused on the essentials of online learning.", ["Lightweight", "Open source", "Free to use"], "Standalone", "https://demo.minivle.com", "live"),
            ("Critical Mass Attendance", "A student-centred attendance app.", "Reduce the administrative load on teachers while giving students a clearer attendance experience.", ["Less admin", "Student-centred", "VLE-ready"], "LTI 1.3", "https://cmattendance.com", "live"),
            ("PrintScanGrade", "Elegant MCQ assessment without expensive scanning equipment.", "A practical paper-to-digital examination workflow for institutions.", ["Lower cost", "Paper-based", "Simple processing"], "LTI 1.3", "https://printscangrade.com", "live"),
            ("Assessment Compass", "Assessment oversight and moderation for Canvas institutions.", "A focused administrative tool for reviewing, overseeing and moderating assessment activity.", ["Oversight", "Moderation", "Scoped API access"], "LTI 1.3 · Canvas only", "", "demo"),
            ("ForeverMCQ", "Dynamic practice from your teaching content.", "Transform transcripts, slides and other content into a rich quiz engine for repeated student practice.", ["Dynamic quizzes", "Focus signals", "Formative practice"], "LTI 1.3 or standalone", "", "development"),
            ("MachinaViva", "AI-supported oral and viva assessment.", "Interactive tutor-mode vivas that help students explain and strengthen their understanding through chat or hands-free conversation.", ["Anonymous demo", "Tutor-mode viva", "Transcript review"], "LTI 1.3 or standalone", "https://machinaviva.uniwebdev.co.uk/demo/", "demo"),
        ]
        for order, (name, strapline, description, benefits, integration, url, status) in enumerate(items):
            Application.objects.update_or_create(name=name, defaults=dict(slug=name.lower().replace(" ", "-"), strapline=strapline, description=description, benefits=benefits, integration=integration, website_url=url, status=status, sort_order=order))
        MeetingType.objects.get_or_create(name="Introductory conversation", defaults={"duration_minutes": 30, "description": "A focused first conversation about an educational application."})
        self.stdout.write(self.style.SUCCESS("Seeded UniWebDev content."))


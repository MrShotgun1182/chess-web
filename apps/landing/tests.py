from django.test import SimpleTestCase
from django.urls import reverse


class LandingTests(SimpleTestCase):
    def test_persian_homepage_and_photographs(self) -> None:
        response = self.client.get("/")
        self.assertTemplateUsed(response, "landing/home.html")
        self.assertContains(response, '<html lang="fa" dir="rtl">')
        self.assertContains(response, "امیرمحمد حمیدی")
        for image in (
            "hearo-section-photo.png",
            "landingpage-person-photo1.png",
            "landingpage-person-photo2.png",
        ):
            self.assertContains(response, f"/static/landing/{image}", count=1)

    def test_course_options_and_section_links(self) -> None:
        response = self.client.get(reverse("home"))
        for section in ("courses", "about", "shop"):
            self.assertContains(response, f'href="#{section}"')
            self.assertContains(response, f'id="{section}"', count=1)
        for key, label in (("live", "برنامه کلاس‌ها"), ("recorded", "فهرست درس‌ها")):
            self.assertContains(response, f'aria-controls="{key}"')
            self.assertContains(response, f'id="{key}"', count=1)
            self.assertContains(response, label)

    def test_read_only(self) -> None:
        self.assertEqual(self.client.head("/").status_code, 200)
        self.assertEqual(self.client.post("/").status_code, 405)

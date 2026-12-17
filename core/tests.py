from django.template.loader import render_to_string
from django.test import SimpleTestCase
from django.urls import reverse


class BootstrapTests(SimpleTestCase):
    def test_liveness(self):
        response = self.client.get(reverse("health"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_liveness_is_read_only(self):
        self.assertEqual(self.client.post(reverse("health")).status_code, 405)

    def test_base_links_compiled_stylesheet(self):
        self.assertIn('href="/static/css/output.css"', render_to_string("base.html"))

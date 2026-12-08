from django.test import TestCase
from django.urls import reverse

from .models import Entry


class GuestbookTests(TestCase):
    def test_guestbook_get_displays_form_and_entries(self):
        Entry.objects.create(name="Ari", message="Hello!")

        response = self.client.get(reverse("guestbook"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "csrfmiddlewaretoken")
        self.assertContains(response, "Hello!")

    def test_invalid_submission_rerenders_errors_without_saving(self):
        response = self.client.post(
            reverse("guestbook"),
            {"name": "", "message": "A message without a name"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertFormError(response.context["form"], "name", "This field is required.")
        self.assertEqual(Entry.objects.count(), 0)

    def test_valid_submission_saves_and_redirects(self):
        response = self.client.post(
            reverse("guestbook"),
            {"name": "Ari", "message": "Hello, guestbook!"},
        )

        self.assertRedirects(response, reverse("guestbook"))
        self.assertTrue(
            Entry.objects.filter(name="Ari", message="Hello, guestbook!").exists()
        )

    def test_post_without_csrf_token_is_rejected(self):
        client = self.client_class(enforce_csrf_checks=True)

        response = client.post(
            reverse("guestbook"),
            {"name": "Ari", "message": "Hello, guestbook!"},
        )

        self.assertEqual(response.status_code, 403)

from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model


class PortfolioAuthenticationTests(TestCase):
    def test_portfolio_redirects_anonymous_users_to_login(self):
        response = self.client.get(reverse("home"))
        self.assertRedirects(response, f'{reverse("login")}?next={reverse("home")}')

    def test_registration_logs_user_in_and_opens_portfolio(self):
        response = self.client.post(reverse("register"), {
            "username": "portfolio_user",
            "email": "portfolio@example.com",
            "password1": "StrongPass!2026",
            "password2": "StrongPass!2026",
        })
        self.assertRedirects(response, reverse("home"))
        self.assertTrue(get_user_model().objects.filter(username="portfolio_user").exists())
        self.assertEqual(str(self.client.session.get("_auth_user_id")), str(get_user_model().objects.get(username="portfolio_user").pk))

    def test_login_opens_portfolio(self):
        user = get_user_model().objects.create_user(username="existing", password="StrongPass!2026")
        response = self.client.post(reverse("login"), {"username": user.username, "password": "StrongPass!2026"})
        self.assertRedirects(response, reverse("home"))

    def test_logout_requires_post_and_ends_session(self):
        user = get_user_model().objects.create_user(username="existing", password="StrongPass!2026")
        self.client.force_login(user)
        response = self.client.post(reverse("logout"))
        self.assertRedirects(response, reverse("login"))
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_project_pages_are_protected(self):
        for url in (reverse("digital_clock"), reverse("project_detail", args=["resume-analysis"])):
            response = self.client.get(url)
            self.assertEqual(response.status_code, 302)

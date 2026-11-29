from django.test import TestCase
from django.contrib.auth.models import User


class AuthTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="student", password="password123")
        self.admin = User.objects.create_superuser(
            username="admin", password="password123", email="admin@test.com"
        )

    def test_signup_page_accessible(self):
        response = self.client.get("/register/")
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "registration/register.html")

    def test_login_page_accessible(self):
        response = self.client.get("/accounts/login/")
        self.assertEqual(response.status_code, 200)

    def test_login_success(self):
        login_successful = self.client.login(username="student", password="password123")
        self.assertTrue(login_successful)

    def test_admin_link_hidden_for_user(self):
        self.client.login(username="student", password="password123")
        response = self.client.get("/")
        self.assertNotContains(response, 'href="/admin/"')

    def test_admin_link_visible_for_admin(self):
        self.client.login(username="admin", password="password123")
        response = self.client.get("/")
        self.assertContains(response, 'href="/admin/"')

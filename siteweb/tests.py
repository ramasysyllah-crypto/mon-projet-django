from django.test import Client, TestCase


class PublicPagesTests(TestCase):
    def test_homepage_is_available(self):
        response = Client().get("/")
        self.assertEqual(response.status_code, 200)

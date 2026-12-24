from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework.authtoken.models import Token
from rest_framework import status
from summarizer.models import Photo


class SummarizerAPITests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(username='Nepton', password='star12345689', email='mary@gmail.com')
        self.token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION="Token " + self.token.key)


    def test_register(self):
        response = self.client.post("/register/", {'username': 'mary', 'password': '202620270', 'email': 'Nepton@gmail.com'}, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)


    def test_login(self):
        response = self.client.post("/login/", {'username': 'Nepton', 'password': 'star12345689'}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("token", response.data)


    def test_create_photo(self):
        response = self.client.post(
            "/calculate/photo/",{
             'format': 'image',
             'size': 2048,
             'dimensions': 1080
             },
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)


    def test_list_photos(self):
        Photo.objects.create(
            format='image',
            size=2048,
            dimensions=1080,
            owner=self.user
        )
        response = self.client.get("/calculate/photo/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
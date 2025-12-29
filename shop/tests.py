from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

class AuthTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )

    def test_login(self):
        response = self.client.post(reverse('login'), {
            'username': 'testuser',
            'password': 'testpass123'
        })
        self.assertEqual(response.status_code, 302)

class ProductPageTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='user',
            password='pass'
        )
        self.client.login(username='user', password='pass')

    def test_products_page(self):
        response = self.client.get(reverse('products'))
        self.assertEqual(response.status_code, 200)


from .models import Product

class CartTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='cartuser',
            password='pass'
        )
        self.product = Product.objects.create(
            name="Item",
            description="Test",
            price=100,
            stock=5
        )
        self.client.login(username='cartuser', password='pass')

    def test_add_to_cart(self):
        response = self.client.post(
            reverse('add_to_cart', args=[self.product.id])
        )
        self.assertEqual(response.status_code, 302)

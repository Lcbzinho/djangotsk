from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from django.test import TestCase
from .models import Book


class BookAPITests(TestCase):
	def setUp(self):
		self.client = APIClient()
		self.list_url = "/api/books/"

		self.book = Book.objects.create(
			title="Django for APIs",
			author="William S. Vincent",
			published_date="2020-01-01",
			isbn="1234567890123",
			pages=200,
		)

	def test_list_books(self):
		response = self.client.get(self.list_url)
		self.assertEqual(response.status_code, status.HTTP_200_OK)
		self.assertGreaterEqual(len(response.data), 1)

	def test_create_book(self):
		payload = {
			"title": "Two Scoops of Django",
			"author": "Daniel Roy Greenfeld",
			"published_date": "2021-05-15",
			"isbn": "9876543210987",
			"pages": 350,
		}
		response = self.client.post(self.list_url, payload, format="json")
		self.assertEqual(response.status_code, status.HTTP_201_CREATED)
		self.assertEqual(Book.objects.count(), 2)

	def test_retrieve_book(self):
		url = f"{self.list_url}{self.book.id}/"
		response = self.client.get(url)
		self.assertEqual(response.status_code, status.HTTP_200_OK)
		self.assertEqual(response.data["id"], self.book.id)

	def test_update_book(self):
		url = f"{self.list_url}{self.book.id}/"
		payload = {"pages": 250}
		response = self.client.patch(url, payload, format="json")
		self.assertEqual(response.status_code, status.HTTP_200_OK)
		self.book.refresh_from_db()
		self.assertEqual(self.book.pages, 250)

	def test_delete_book(self):
		url = f"{self.list_url}{self.book.id}/"
		response = self.client.delete(url)
		self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
		self.assertFalse(Book.objects.filter(id=self.book.id).exists())

# Create your tests here.

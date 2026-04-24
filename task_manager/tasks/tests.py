from datetime import timedelta

from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Task


class TaskApiTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="user1",
            email="user1@example.com",
            password="password123",
        )
        self.other_user = User.objects.create_user(
            username="user2",
            email="user2@example.com",
            password="password123",
        )
        self.client.force_authenticate(user=self.user)

    def test_user_sees_only_own_tasks(self):
        Task.objects.create(
            user=self.user,
            title="My Task",
            description="Mine",
            due_date=timezone.localdate() + timedelta(days=2),
        )
        Task.objects.create(
            user=self.other_user,
            title="Other Task",
            description="Not mine",
            due_date=timezone.localdate() + timedelta(days=2),
        )

        response = self.client.get(reverse("task-list-create"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["title"], "My Task")

    def test_status_filter(self):
        Task.objects.create(
            user=self.user,
            title="Pending Task",
            description="Pending",
            status="Pending",
            due_date=timezone.localdate() + timedelta(days=2),
        )
        Task.objects.create(
            user=self.user,
            title="Completed Task",
            description="Done",
            status="Completed",
            due_date=timezone.localdate() + timedelta(days=3),
        )

        response = self.client.get(reverse("task-list-create"), {"status": "Completed"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["status"], "Completed")

    def test_due_date_cannot_be_past(self):
        payload = {
            "title": "Bad Task",
            "description": "Invalid due date",
            "due_date": str(timezone.localdate() - timedelta(days=1)),
        }

        response = self.client.post(reverse("task-list-create"), payload, format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("due_date", response.data)

    def test_description_is_optional(self):
        payload = {
            "title": "No Description Task",
            "due_date": str(timezone.localdate() + timedelta(days=2)),
        }

        response = self.client.post(reverse("task-list-create"), payload, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["description"], "")

    def test_retrieve_single_task(self):
        task = Task.objects.create(
            user=self.user,
            title="Single Task",
            description="Check detail endpoint",
            due_date=timezone.localdate() + timedelta(days=2),
        )
        response = self.client.get(reverse("task-detail", kwargs={"pk": task.id}))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["title"], "Single Task")

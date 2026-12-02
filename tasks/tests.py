from django.test import TestCase

from datetime import timedelta
from unittest.mock import patch
from django.contrib.auth.models import User
from django.core.management import call_command
from django.test import TestCase
from django.utils import timezone
from tasks.models import Task

'''
class DueReminderCommandTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="tester", password="password123")
        self.now = timezone.now()

    @patch("tasks.management.commands.send_due_reminders.send_line_message", return_value=True)
    def test_sends_reminder_only_for_uncompleted_due_within_24h(self, mock_send):
        due_soon = Task.objects.create(
            user=self.user,
            company_name="A社",
            next_action="一次面接",
            due_date=self.now + timedelta(hours=6),
            completed=False,
            reminded=False,
        )
        Task.objects.create(
            user=self.user,
            company_name="B社",
            next_action="ES提出",
            due_date=self.now + timedelta(hours=48),
            completed=False,
            reminded=False,
        )
        Task.objects.create(
            user=self.user,
            company_name="C社",
            next_action="説明会",
            due_date=self.now + timedelta(hours=2),
            completed=True,
            reminded=False,
        )

        call_command("send_due_reminders")

        due_soon.refresh_from_db()
        self.assertEqual(mock_send.call_count, 1)
        self.assertTrue(due_soon.reminded)

        # 2回目の実行では既に reminded=True のため再送信されない
        call_command("send_due_reminders")
        self.assertEqual(mock_send.call_count, 1)

    @patch("tasks.management.commands.send_due_reminders.send_line_message", return_value=False)
    def test_does_not_mark_reminded_when_send_fails(self, mock_send):
        task = Task.objects.create(
            user=self.user,
            company_name="D社",
            next_action="Webテスト",
            due_date=self.now + timedelta(hours=3),
            completed=False,
            reminded=False,
        )

        call_command("send_due_reminders")

        task.refresh_from_db()
        self.assertEqual(mock_send.call_count, 1)
        self.assertFalse(task.reminded)

        '''
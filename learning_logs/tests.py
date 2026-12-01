from django.test import TestCase
from django.urls import reverse

from .models import Entry, Topic


class LearningLogsTests(TestCase):
    def test_index_page(self):
        response = self.client.get(reverse('learning_logs:index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Learning Log helps you keep track')

    def test_entry_str(self):
        topic = Topic.objects.create(text='Django')
        entry = Entry.objects.create(topic=topic, text='A short entry')
        self.assertEqual(str(entry), 'A short entry')

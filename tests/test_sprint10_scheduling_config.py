from pathlib import Path
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'site' / 'solutions'))
import scheduling_config_views as views
import tenant_branding


class ConfigurationTests(unittest.TestCase):
    def setUp(self):
        self.user = {'id': 5, 'organization_slug': 'solutions'}
        self.scope = SimpleNamespace(user_id=5, organization_slug='solutions')
        self.data = {'action': 'calendar.create', 'slug': 'office', 'name': 'Office',
                     'timezone': 'UTC', 'csrf': views.token('session-a')}

    def test_authorized_create(self):
        with patch.object(views.scheduling_boundary, 'require', return_value=self.scope) as auth, \
             patch.object(views.scheduling_admin, 'create_calendar') as create:
            views.submit(self.user, 'solutions', 'session-a', self.data)
        auth.assert_called_once_with(5, 'solutions', 'admin')
        create.assert_called_once_with(5, 'solutions', slug='office', name='Office', timezone_name='UTC')

    def test_wrong_session_denied_before_mutation(self):
        with patch.object(views.scheduling_boundary, 'require', return_value=self.scope), \
             patch.object(views.scheduling_admin, 'create_calendar') as create:
            with self.assertRaises(PermissionError):
                views.submit(self.user, 'solutions', 'session-b', self.data)
            create.assert_not_called()

    def test_staff_denied(self):
        with patch.object(views.scheduling_boundary, 'require', side_effect=PermissionError), \
             patch.object(views.scheduling_admin, 'create_calendar') as create:
            with self.assertRaises(PermissionError):
                views.submit(self.user, 'solutions', 'session-a', self.data)
            create.assert_not_called()

    def test_foreign_scope_denied(self):
        with patch.object(views.scheduling_boundary, 'require', return_value=SimpleNamespace(user_id=5, organization_slug='adventures')):
            with self.assertRaises(PermissionError):
                views.submit(self.user, 'adventures', 'session-a', self.data)

    def test_empty_form_contains_session_token(self):
        with patch.object(views.scheduling_boundary, 'require', return_value=self.scope), \
             patch.object(tenant_branding, 'get_branding', return_value=None), \
             patch.object(views.scheduling_calendars, 'list_calendars', return_value=[]):
            body = views.render(self.user, 'solutions', 'session-a')
        self.assertIn(views.token('session-a'), body)
        self.assertIn('New calendar', body)
        self.assertNotIn('session-a', body)

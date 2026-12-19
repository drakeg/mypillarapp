from types import SimpleNamespace as Row
import sys
from pathlib import Path
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'site' / 'solutions'))
import scheduling_workspace as workspace
import tenant_branding


class SchedulingWorkspaceTests(unittest.TestCase):
    def setUp(self):
        self.user = {'id': 5, 'organization_slug': 'solutions'}
        self.scope = Row(user_id=5, organization_slug='solutions', can_administer=False)

    def test_staff_agenda_escapes_names_and_displays_local_time(self):
        calendar = Row(id=1, name='<script>alert(1)</script>', timezone='UTC')
        appointment = Row(id=7, calendar_id=1, start_at=1767261600,
                          end_at=1767265200, status='confirmed')
        with patch.object(workspace.scheduling_boundary, 'require', return_value=self.scope) as auth, \
             patch.object(tenant_branding, 'get_branding', return_value=None), \
             patch.object(workspace.scheduling_admin, 'overview', return_value=Row(calendars=[calendar], appointments=[appointment])) as overview:
            body = workspace.render(self.user, 'solutions', calendar_id=1, day='2026-01-01')
        auth.assert_called_once_with(5, 'solutions', 'manage')
        self.assertEqual(86400, overview.call_args.kwargs['end_at'] - overview.call_args.kwargs['start_at'])
        self.assertEqual(1, overview.call_args.kwargs['calendar_id'])
        self.assertIn('Appointment #7', body)
        self.assertIn('&lt;script&gt;', body)
        self.assertNotIn('<script>', body)
        self.assertIn('UTC', body)

    def test_viewer_denied_before_loading_appointments(self):
        with patch.object(workspace.scheduling_boundary, 'require', side_effect=PermissionError), \
             patch.object(workspace.scheduling_admin, 'overview') as overview:
            with self.assertRaises(PermissionError):
                workspace.render(self.user, 'solutions')
            overview.assert_not_called()

    def test_foreign_context_denied(self):
        with patch.object(workspace.scheduling_boundary, 'require', return_value=Row(user_id=5, organization_slug='adventures')), \
             patch.object(workspace.scheduling_admin, 'overview') as overview:
            with self.assertRaises(PermissionError):
                workspace.render(self.user, 'adventures')
            overview.assert_not_called()

    def test_empty_schedule_and_invalid_date(self):
        with patch.object(workspace.scheduling_boundary, 'require', return_value=self.scope), \
             patch.object(tenant_branding, 'get_branding', return_value=None), \
             patch.object(workspace.scheduling_admin, 'overview', return_value=Row(calendars=[], appointments=[])):
            self.assertIn('No appointments for this date', workspace.render(self.user, 'solutions', day='2026-01-01'))
            with self.assertRaises(ValueError):
                workspace.render(self.user, 'solutions', day='not-a-date')

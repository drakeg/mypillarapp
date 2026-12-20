from datetime import datetime
from pathlib import Path
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'site' / 'solutions'))
import scheduling_config_views as views


class AvailabilityEditorTests(unittest.TestCase):
    def setUp(self):
        self.user = {'id': 7, 'organization_slug': 'solutions'}
        self.scope = SimpleNamespace(user_id=7, organization_slug='solutions')
        self.resource = SimpleNamespace(id=13, calendar_id=5, status='active')
        self.calendar = SimpleNamespace(id=5, status='published', timezone='America/New_York')
        self.csrf = views.token('session')
        self.authorization = patch.object(views.scheduling_boundary, 'require', return_value=self.scope)
        self.authorization.start()
        self.addCleanup(self.authorization.stop)

    def test_weekly_hours_are_local_wall_clock_minutes(self):
        data = {'action':'availability.add', 'csrf':self.csrf, 'resource_id':'13',
                'weekday':'0', 'start':'09:15', 'end':'17:30'}
        with patch.object(views.scheduling_availability,'get_resource',return_value=self.resource), \
             patch.object(views.scheduling_calendars,'get_calendar',return_value=self.calendar), \
             patch.object(views.scheduling_admin,'add_weekly_availability') as write:
            views.submit(self.user,'solutions','session',data)
        write.assert_called_once_with(7,'solutions',13,weekday=0,start_minute=555,end_minute=1050)

    def test_blackout_converts_calendar_local_time_to_utc(self):
        data = {'action':'blackout.add','csrf':self.csrf,'resource_id':'13',
                'start':'2026-12-21T09:00','end':'2026-12-21T10:00','reason':'Holiday'}
        with patch.object(views.scheduling_availability,'get_resource',return_value=self.resource), \
             patch.object(views.scheduling_calendars,'get_calendar',return_value=self.calendar), \
             patch.object(views.scheduling_admin,'add_blackout') as write:
            views.submit(self.user,'solutions','session',data)
        expected_start = int(datetime.fromisoformat('2026-12-21T14:00:00+00:00').timestamp())
        write.assert_called_once_with(7,'solutions',13,start_at=expected_start,
                                      end_at=expected_start+3600,reason='Holiday')

    def test_invalid_csrf_rejected_before_write(self):
        with patch.object(views.scheduling_availability,'get_resource') as resource:
            with self.assertRaises(PermissionError):
                views.submit(self.user,'solutions','wrong',
                             {'action':'availability.add','csrf':self.csrf,'resource_id':'13'})
            resource.assert_not_called()

    def test_foreign_resource_rejected(self):
        with patch.object(views.scheduling_availability,'get_resource',return_value=None), \
             patch.object(views.scheduling_admin,'add_blackout') as write:
            with self.assertRaises(PermissionError):
                views.submit(self.user,'solutions','session',{'action':'blackout.add',
                             'csrf':self.csrf,'resource_id':'999'})
            write.assert_not_called()

    def test_dst_gap_rejected(self):
        with self.assertRaises(ValueError):
            views._local_epoch('2027-03-14T02:30','America/New_York')

    def test_time_input_rejects_invalid_or_negative_minutes(self):
        for value in ('25:00','24:01','12:99','-1:00','bad'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                views._minute(value)


if __name__ == '__main__':
    unittest.main()

from io import BytesIO
from pathlib import Path
import re
import sys
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import urlencode

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'site' / 'solutions'))

import branding_settings
import messaging
import server
import tenant_auth
import tenant_branding
import tenant_context
import tenant_memberships


class Request(server.Handler):
    """Exercise actual request handlers with form-encoded input and a real DB."""
    def __init__(self, path, host, session='', data=None):
        self.path = path
        self.command = 'POST' if data is not None else 'GET'
        body = urlencode(data or {}).encode()
        self.headers = {'Host': host, 'Cookie': f'{tenant_auth.SESSION_COOKIE}={session}',
                        'Content-Type': 'application/x-www-form-urlencoded',
                        'Content-Length': str(len(body))}
        self.rfile, self.wfile = BytesIO(body), BytesIO()
        self.response_headers = {}
        if self.command == 'POST':
            self.do_POST()
        else:
            self.do_GET()
        self.body = self.wfile.getvalue().decode()

    def send_response(self, status):
        self.status = status

    def send_header(self, key, value):
        self.response_headers[key] = value

    def end_headers(self):
        pass


class BrandingSettingsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        db = Path(self.tmp.name) / 'test.sqlite3'
        for module in (messaging, tenant_auth):
            for attr, val in [('DATA_DIR', db.parent), ('DB_PATH', db)]:
                patcher = patch.object(module, attr, val)
                patcher.start()
                self.addCleanup(patcher.stop)
        self.host = tenant_auth.PRIMARY_DOMAIN
        self.other_host = 'other.example.test'
        tenant_context.register_domain('adventures', self.other_host)
        self.owner = self.account('owner', 'owner')
        self.staff = self.account('staff', 'staff')
        self.other = self.account('other', 'owner', 'adventures')
        self.data = dict(site_name='Acme Repair', tagline='Repairs on the go', logo_url='https://example.test/acme.png',
                         primary_color='#000000', secondary_color='#ffffff', support_email='help@acme.test')
        self.path = branding_settings.PATH

    def account(self, name, role, slug='solutions'):
        with patch.object(messaging, 'send_email'):
            ok, reason = tenant_auth.register_user(organization_slug=slug, first_name=name,
                last_name='Test', email=f'{name}@example.test', password='secure-test-password')
        self.assertTrue(ok, reason)
        with tenant_auth.db() as conn:
            user_id = conn.execute('SELECT id FROM auth_users WHERE email=?', (f'{name}@example.test',)).fetchone()['id']
            conn.execute('UPDATE auth_users SET is_active=1 WHERE id=?', (user_id,))
            session = tenant_auth._new_session(conn, user_id)
            conn.commit()
        self.assertTrue(tenant_memberships.set_membership_role(user_id, slug, role)[0])
        return session

    def test_save_is_reflected_on_login_and_isolated(self):
        get = Request(self.path, self.host, self.owner)
        self.assertEqual(get.status, 200)
        csrf = re.search(r'name="csrf" value="([^"]+)"', get.body).group(1)
        response = Request(self.path, self.host, self.owner, dict(self.data, csrf=csrf, organization_slug='adventures'))
        self.assertEqual(response.status, 200)
        self.assertIn('Branding updated.', response.body)
        login = Request('/login', self.host)
        self.assertIn('<title>Login - Acme Repair</title>', login.body)
        self.assertIn('rel="icon" href="https://example.test/acme.png"', login.body)
        self.assertIn('--tenant-button-text:#ffffff', login.body)
        self.assertIn('Repairs on the go', login.body)
        self.assertIn('help@acme.test', login.body)
        self.assertIn('Branding settings', Request('/dashboard', self.host, self.owner).body)
        self.assertNotIn('Branding settings', Request('/dashboard', self.host, self.staff).body)
        # HTML forms omit empty optional values when parsed; clearing them must work.
        cleared = Request(self.path, self.host, self.owner, dict(self.data, csrf=csrf, tagline='', logo_url='', support_email=''))
        self.assertEqual(cleared.status, 200)
        self.assertEqual(tenant_branding.get_branding('solutions').logo_url, '')
        self.assertNotIn('Acme Repair', Request('/login', self.other_host).body)
        register = Request('/register', self.host)
        self.assertNotIn('Mad Mallards Adventures', register.body)
        self.assertNotIn('name="organization"', register.body)
        self.assertIn('Acme Repair', register.body)

    def test_unauthorized_and_invalid_posts_do_not_mutate(self):
        self.assertEqual(Request(self.path, self.host).status, 303)
        self.assertEqual(Request(self.path, self.host, self.staff).status, 403)
        self.assertEqual(Request(self.path, self.other_host, self.owner).status, 303)
        for session, csrf, status in [(self.staff, branding_settings._token(self.staff), 403),
                                      (self.owner, branding_settings._token(self.other), 403),
                                      (self.owner, 'é', 403)]:
            self.assertEqual(Request(self.path, self.host, session, dict(self.data, csrf=csrf)).status, status)
        for url in ('javascript:alert(1)', 'https://[broken', 'https://user:pass@example.test'):
            result = Request(self.path, self.host, self.owner,
                             dict(self.data, csrf=branding_settings._token(self.owner), logo_url=url))
            self.assertEqual(result.status, 400)
        self.assertNotEqual(tenant_branding.get_branding('solutions').site_name, 'Acme Repair')

    def test_auth_email_subjects_and_registration_feedback(self):
        self.assertTrue(tenant_branding.update_branding('solutions', site_name='Acme Repair')[0])
        with patch.object(messaging, 'send_email') as send:
            response = Request('/register', self.host, data=dict(first_name='New', last_name='Customer',
                               email='new@example.test', password='secure-test-password',
                               password_confirm='secure-test-password'))
            self.assertEqual(response.status, 200)
            self.assertIn('<title>Registration - Acme Repair</title>', response.body)
            self.assertEqual(send.call_args.args[0], 'Verify your Acme Repair account')
            Request('/forgot-password', self.host, data={'email': 'owner@example.test'})
            self.assertEqual(send.call_args.args[0], 'Reset your Acme Repair password')

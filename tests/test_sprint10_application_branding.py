import sys
from pathlib import Path
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'site' / 'solutions'))
import application_branding
import tenant_branding
import tenant_auth


class ApplicationBrandingTests(unittest.TestCase):
    def test_distinct_tenants_and_neutral_fallback(self):
        def brand(slug):
            return tenant_branding.TenantBranding(slug.title(), '', '', '#123456', '#abcdef', '')
        with patch.object(tenant_branding, 'get_branding', side_effect=brand):
            a = tenant_auth.render_login(organization_slug='alpha')
            b = tenant_auth.render_login(organization_slug='beta')
            neutral = tenant_auth.render_login()
        self.assertIn('<title>Login - Alpha</title>', a)
        self.assertIn('<title>Login - Beta</title>', b)
        self.assertNotIn('Alpha', b)
        self.assertIn('<title>Login - Business workspace</title>', neutral)
        self.assertIn('--tenant-primary:#123456', a)

    def test_untrusted_brand_values_are_safe(self):
        brand = tenant_branding.TenantBranding('<script>bad</script>', '', 'javascript:alert(1)', 'red}</style>', '#abcdef', '')
        with patch.object(tenant_branding, 'get_branding', return_value=brand):
            body = application_branding.page('Test', '<p>Content</p>', organization_slug='alpha')
        self.assertIn('&lt;script&gt;', body)
        self.assertNotIn('<script>', body)
        self.assertNotIn('javascript:', body)
        self.assertNotIn('red}', body)
        self.assertIn('--tenant-primary:#1f6f5f', body)

    def test_logo_and_footer(self):
        brand = tenant_branding.TenantBranding('Acme', '', 'https://example.com/logo.png', '#123456', '#abcdef', '')
        with patch.object(tenant_branding, 'get_branding', return_value=brand):
            body = application_branding.page('Account', '', organization_slug='acme')
        self.assertIn('src="https://example.com/logo.png"', body)
        self.assertIn('<title>Account - Acme</title>', body)
        self.assertIn('MIT licensed software', body)
        self.assertNotIn('Mad Mallard', body.split('<footer')[0])

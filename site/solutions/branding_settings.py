"""Owner/admin management of the existing tenant branding record."""
import hashlib
import hmac
from html import escape

import application_branding
import tenant_branding
import tenant_memberships

PATH = '/staff/branding'
FIELDS = (
    ('site_name', 'Business display name', 'text', True),
    ('tagline', 'Tagline', 'text', False),
    ('logo_url', 'Logo URL (also used as browser icon)', 'url', False),
    ('primary_color', 'Primary color', 'color', True),
    ('secondary_color', 'Secondary color', 'color', True),
    ('support_email', 'Support email', 'email', False),
)


def can_edit(user, slug):
    return bool(user and user['organization_slug'] == slug
                and tenant_memberships.has_role(user['id'], slug, 'owner', 'admin'))


def _token(session):
    if not session:
        raise PermissionError('Authentication required.')
    return hmac.new(session.encode(), b'tenant-branding-v1', hashlib.sha256).hexdigest()


def render(user, slug, session, message='', error=False):
    if not can_edit(user, slug):
        raise PermissionError('Branding access denied.')
    brand = application_branding.identity(slug)
    fields = ''.join(
        f'<label>{label}<input type="{kind}" name="{key}" value="{escape(getattr(brand, key))}"'
        f'{" required" if required else ""}></label>'
        for key, label, kind, required in FIELDS
    )
    notice = f'<p role="{"alert" if error else "status"}">{escape(message)}</p>' if message else ''
    return application_branding.page(
        'Branding settings',
        '<p><a href="/dashboard">Back to dashboard</a></p><h1>Branding settings</h1>'
        '<p>Customize the identity used on account, portal and scheduling pages. '
        'Use a publicly accessible HTTPS image for your logo.</p>' + notice
        + f'<form method="post" action="{PATH}" class="contact-panel">'
        + f'<input type="hidden" name="csrf" value="{_token(session)}">'
        + fields + '<button type="submit" class="btn primary">Save branding</button></form>',
        organization_slug=slug,
    )


def submit(user, slug, session, payload):
    if not can_edit(user, slug):
        raise PermissionError('Branding access denied.')
    supplied = payload.get('csrf') if isinstance(payload, dict) else None
    if not isinstance(supplied, str) or not supplied.isascii() or not hmac.compare_digest(_token(session), supplied):
        raise PermissionError('Invalid form token.')
    values = {key: payload.get(key, None if required else '') for key, _, _, required in FIELDS}
    if any(not isinstance(value, str) for value in values.values()):
        return False, 'Invalid branding values.'
    return tenant_branding.update_branding(slug, **values)

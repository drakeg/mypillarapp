"""Shared tenant identity for application surfaces; no global mutable branding."""
from html import escape
import re

import tenant_branding


def identity(organization_slug=None):
    brand = tenant_branding.get_branding(organization_slug) if organization_slug else None
    if brand and brand.site_name.strip():
        return brand
    return tenant_branding.TenantBranding('Business workspace', '', '', '#1f6f5f', '#f4b942', '')


def name_for_email(organization_slug):
    # Legacy stored names may contain whitespace/control characters.
    name = identity(organization_slug).site_name
    return ' '.join(''.join(c if ord(c) >= 32 else ' ' for c in name).split())


def _button_text(color):
    rgb = [int(color[i:i+2], 16) / 255 for i in (1, 3, 5)]
    linear = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in rgb]
    luminance = sum(v * weight for v, weight in zip(linear, (.2126, .7152, .0722)))
    return '#000000' if luminance > .179 else '#ffffff'


def page(title, content, *, organization_slug=None):
    brand = identity(organization_slug)
    colors = [value if re.fullmatch(r'#[0-9a-fA-F]{6}', value) else fallback
              for value, fallback in ((brand.primary_color, '#1f6f5f'), (brand.secondary_color, '#f4b942'))]
    logo = favicon = ''
    if brand.logo_url and tenant_branding._valid_url(brand.logo_url):
        url = escape(brand.logo_url)
        logo = f'<img src="{url}" alt="" width="40" height="40" referrerpolicy="no-referrer">'
        favicon = f'<link rel="icon" href="{url}">'
    name = escape(brand.site_name)
    tagline = f'<small>{escape(brand.tagline)}</small>' if brand.tagline else ''
    support = f'<p>Support: {escape(brand.support_email)}</p>' if brand.support_email else ''
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        f'<title>{escape(str(title))} - {name}</title>'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<meta name="referrer" content="no-referrer">'
        f'{favicon}<link rel="stylesheet" href="/assets/styles.css">'
        f'<style>:root{{--tenant-primary:{colors[0]};--tenant-secondary:{colors[1]};--tenant-button-text:{_button_text(colors[0])}}}'
        '.tenant-identity{display:flex;align-items:center;gap:0.75rem;border-bottom:2px solid var(--tenant-primary);padding:1rem 0}'
        '.conversation-shell .btn.primary{background:var(--tenant-primary);color:var(--tenant-button-text);box-shadow:none}'
        '.conversation-shell .btn.secondary{border-color:var(--tenant-secondary)}'
        '.conversation-shell :focus-visible{outline:2px solid var(--tenant-secondary);outline-offset:3px}'
        '.tenant-identity img{object-fit:contain}.tenant-identity small{display:block;color:var(--muted)}'
        '.tenant-credit{width:100%;margin-top:2rem;font-size:.85rem}</style>'
        '</head><body class="conversation-page"><main class="conversation-shell">'
        f'<header class="tenant-identity">{logo}<div><strong>{name}</strong>{tagline}</div></header>'
        f'{content}<footer class="tenant-credit">{support}MIT licensed software · Developed by Mad Mallard Solutions</footer>'
        '</main></body></html>'
    )

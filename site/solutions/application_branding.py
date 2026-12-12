"""Shared tenant identity for application surfaces; no global mutable branding."""
from html import escape
import re
from urllib.parse import urlsplit

import tenant_branding


def identity(organization_slug=None):
    brand = tenant_branding.get_branding(organization_slug) if organization_slug else None
    if brand and brand.site_name.strip():
        return brand
    return tenant_branding.TenantBranding('Business workspace', '', '', '#1f6f5f', '#f4b942', '')


def page(title, content, *, organization_slug=None):
    brand = identity(organization_slug)
    colors = [value if re.fullmatch(r'#[0-9a-fA-F]{6}', value) else fallback
              for value, fallback in ((brand.primary_color, '#1f6f5f'), (brand.secondary_color, '#f4b942'))]
    logo = ''
    try:
        parsed = urlsplit(brand.logo_url)
        if parsed.scheme in {'https', 'http'} and parsed.hostname and not parsed.username and not parsed.password:
            logo = f'<img src="{escape(brand.logo_url)}" alt="" width="40" height="40" referrerpolicy="no-referrer">'
    except ValueError:
        pass
    name = escape(brand.site_name)
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        f'<title>{escape(str(title))} - {name}</title>'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<link rel="stylesheet" href="/assets/styles.css">'
        f'<style>:root{{--tenant-primary:{colors[0]};--tenant-secondary:{colors[1]}}}'
        '.tenant-identity{display:flex;align-items:center;gap:0.75rem;border-bottom:2px solid var(--tenant-primary);padding:1rem 0}'
        '.tenant-identity img{object-fit:contain}.tenant-credit{margin-top:2rem;font-size:.85rem}</style>'
        '</head><body class="conversation-page"><main class="conversation-shell">'
        f'<header class="tenant-identity">{logo}<strong>{name}</strong></header>'
        f'{content}<footer class="tenant-credit">MIT licensed software · Developed by Mad Mallard Solutions</footer>'
        '</main></body></html>'
    )

"""Tenant owner/admin scheduling configuration; session-bound form CSRF."""
import hashlib
import hmac
from html import escape
from datetime import datetime

import scheduling_admin
import scheduling_boundary
import scheduling_calendars
import scheduling_availability
import scheduling_boundary
import tenant_auth

PATH = '/staff/scheduling/config'


def _scope(user, organization_slug):
    scope = scheduling_boundary.require(user['id'], organization_slug, 'admin')
    if user['organization_slug'] != scope.organization_slug:
        raise PermissionError('Scheduling configuration denied.')
    return scope


def token(session):
    if not session:
        raise PermissionError('Authenticated session required.')
    return hmac.new(session.encode(), b'scheduling-config-v1', hashlib.sha256).hexdigest()


def _field(name, label, value='', kind='text'):
    return f'<label>{escape(label)}<input name="{name}" type="{kind}" value="{escape(str(value))}" required></label>'


def _minute(value):
    parts = value.split(':')
    if len(parts) != 2 or not all(part.isascii() and part.isdigit() for part in parts):
        raise ValueError('Invalid availability time.')
    hours, minutes = map(int, parts)
    if hours > 24 or minutes > 59 or (hours == 24 and minutes):
        raise ValueError('Invalid availability time.')
    return hours * 60 + minutes


def _local_epoch(value, timezone):
    try:
        parsed = datetime.strptime(value, '%Y-%m-%dT%H:%M')
    except (TypeError, ValueError) as exc:
        raise ValueError('Invalid blackout date/time.') from exc
    return scheduling_boundary.local_to_utc_epoch(parsed, timezone)


def _form(csrf, action, fields):
    return (f'<form method="post" action="{PATH}" class="contact-panel">'
            f'<input type="hidden" name="csrf" value="{csrf}">'
            f'<input type="hidden" name="action" value="{action}">'
            + fields + '<button class="btn primary" type="submit">Save</button></form>')


def render(user, organization_slug, session):
    scope = _scope(user, organization_slug)
    csrf = token(session)
    calendars = scheduling_calendars.list_calendars(scope.organization_slug)
    sections = [_form(csrf, 'calendar.create', '<h2>New calendar</h2>'
                      + _field('slug', 'Slug') + _field('name', 'Name')
                      + _field('timezone', 'IANA timezone', 'UTC'))]
    for cal in calendars:
        cid = f'<input type="hidden" name="calendar_id" value="{cal.id}">'
        options = ''.join(f'<option value="{s}" {"selected" if cal.status == s else ""}>{s.title()}</option>'
                          for s in ('draft', 'published', 'archived'))
        sections.append(_form(csrf, 'calendar.update', cid
                        + f'<h2>{escape(cal.name)}</h2>'
                        + _field('name', 'Name', cal.name)
                        + _field('timezone', 'IANA timezone', cal.timezone)
                        + _field('horizon', 'Booking horizon days', cal.booking_horizon_days, 'number')
                        + _field('notice', 'Minimum notice minutes', cal.minimum_notice_minutes, 'number')
                        + f'<label>Status<select name="status">{options}</select></label>'))
        services = scheduling_calendars.list_service_types(scope.organization_slug, cal.id)
        sections.append('<section class="contact-panel"><h3>Services</h3><ul>'
                        + (''.join(f'<li>{escape(s.name)} — {s.duration_minutes} minutes ({escape(s.status)})</li>' for s in services)
                           or '<li>No services yet</li>') + '</ul></section>')
        sections.append(_form(csrf, 'service.create', cid + '<h3>New service</h3>'
                        + _field('slug', 'Slug') + _field('name', 'Name')
                        + _field('duration', 'Duration minutes', 30, 'number')
                        + _field('before', 'Buffer before minutes', 0, 'number')
                        + _field('after', 'Buffer after minutes', 0, 'number')
                        + '<label>Status<select name="status"><option>draft</option><option>published</option></select></label>'))
        resources = scheduling_availability.list_resources(scope.organization_slug, cal.id)
        for resource in resources:
            rid = f'<input type="hidden" name="resource_id" value="{resource.id}">'
            slots = scheduling_availability.list_weekly_availability(scope.organization_slug, resource.id)
            blackouts = scheduling_availability.list_blackouts(scope.organization_slug, resource.id)
            weekdays = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')
            slot_rows = ''.join(
                f'<li>{weekdays[item.weekday]} {item.start_minute//60:02d}:{item.start_minute%60:02d}–'
                f'{item.end_minute//60:02d}:{item.end_minute%60:02d}</li>' for item in slots
            ) or '<li>No weekly hours configured</li>'
            blackout_rows = ''.join(
                f'<li>{escape(scheduling_boundary.utc_epoch_to_local(item.start_at, cal.timezone).strftime("%Y-%m-%d %H:%M"))} – '
                f'{escape(scheduling_boundary.utc_epoch_to_local(item.end_at, cal.timezone).strftime("%Y-%m-%d %H:%M"))}'
                f' · {escape(item.reason)}</li>' for item in blackouts
            ) or '<li>No blackout periods</li>'
            sections.append('<section class="contact-panel"><h3>'
                            + escape(resource.name) + ' — weekly hours</h3><ul>' + slot_rows
                            + '</ul><h3>Blackout periods</h3><ul>' + blackout_rows + '</ul></section>')
            choices = ''.join(f'<option value="{day}">{name}</option>' for day, name in enumerate(weekdays))
            sections.append(_form(csrf, 'availability.add', rid
                            + f'<h3>Add weekly hours — {escape(resource.name)}</h3>'
                            + f'<label>Weekday<select name="weekday">{choices}</select></label>'
                            + '<label>Start time<input type="time" name="start" value="09:00" required></label>'
                            + '<label>End time<input type="time" name="end" value="17:00" required></label>'))
            sections.append(_form(csrf, 'blackout.add', rid
                            + f'<h3>Add blackout — {escape(resource.name)}</h3>'
                            + '<label>Start (calendar local time)<input type="datetime-local" name="start" required></label>'
                            + '<label>End (calendar local time)<input type="datetime-local" name="end" required></label>'
                            + '<label>Reason<input name="reason" maxlength="500"></label>'))
        sections.append(_form(csrf, 'resource.create', cid + '<h3>New room or equipment</h3>'
                        + _field('slug', 'Slug') + _field('name', 'Name')
                        + '<label>Kind<select name="kind"><option>room</option><option>equipment</option><option>other</option></select></label>'))
    return tenant_auth.page('Scheduling configuration',
        '<p><a href="/staff/scheduling">← Scheduling workspace</a></p>'
        '<h1>Scheduling configuration</h1>' + ''.join(sections), organization_slug=scope.organization_slug)


def submit(user, organization_slug, session, payload):
    scope = _scope(user, organization_slug)
    supplied = payload.get('csrf') if isinstance(payload, dict) else None
    if not isinstance(supplied, str) or not hmac.compare_digest(token(session), supplied):
        raise PermissionError('Invalid form token.')
    def value(key):
        result = payload.get(key)
        if not isinstance(result, str):
            raise ValueError('Invalid form value.')
        return result
    def number(key):
        return int(value(key))
    actor, org = scope.user_id, scope.organization_slug
    action = value('action')
    if action == 'calendar.create':
        return scheduling_admin.create_calendar(actor, org, slug=value('slug'), name=value('name'), timezone_name=value('timezone'))
    if action == 'calendar.update':
        result = scheduling_admin.update_calendar(actor, org, number('calendar_id'), name=value('name'),
            timezone_name=value('timezone'), booking_horizon_days=number('horizon'),
            minimum_notice_minutes=number('notice'), status=value('status'))
        if result is None:
            raise PermissionError('Calendar unavailable.')
        return result
    if action == 'service.create':
        return scheduling_admin.create_service_type(actor, org, number('calendar_id'), slug=value('slug'),
            name=value('name'), duration_minutes=number('duration'), buffer_before_minutes=number('before'),
            buffer_after_minutes=number('after'), status=value('status'))
    if action in {'availability.add', 'blackout.add'}:
        resource = scheduling_availability.get_resource(org, number('resource_id'))
        if resource is None or resource.status != 'active':
            raise PermissionError('Scheduling resource is unavailable.')
        calendar = scheduling_calendars.get_calendar(org, resource.calendar_id)
        if calendar is None or calendar.status == 'archived':
            raise PermissionError('Scheduling calendar is unavailable.')
        if action == 'availability.add':
            return scheduling_admin.add_weekly_availability(
                actor, org, resource.id, weekday=number('weekday'),
                start_minute=_minute(value('start')), end_minute=_minute(value('end')))
        return scheduling_admin.add_blackout(
            actor, org, resource.id, start_at=_local_epoch(value('start'), calendar.timezone),
            end_at=_local_epoch(value('end'), calendar.timezone), reason=value('reason'))
    if action == 'resource.create':
        if value('kind') not in {'room', 'equipment', 'other'}:
            raise ValueError('Invalid resource kind.')
        return scheduling_admin.create_resource(actor, org, number('calendar_id'), slug=value('slug'),
            name=value('name'), kind=value('kind'))
    raise ValueError('Unknown configuration action.')

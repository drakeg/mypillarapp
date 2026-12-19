"""Read-only tenant staff scheduling workspace."""
from datetime import datetime, timezone
from html import escape

import scheduling_admin
import scheduling_boundary
import tenant_auth


def render(user, organization_slug, *, calendar_id=None, day=None):
    # Customers with viewer membership must never see the staff schedule.
    scope = scheduling_boundary.require(user['id'], organization_slug, 'manage')
    if str(user['organization_slug']) != scope.organization_slug:
        raise PermissionError('Scheduling workspace access denied.')
    config_link = ('<p><a href="/staff/scheduling/config">Configure calendars and services</a></p>' if scope.can_administer else '')
    now = tenant_auth.now()
    if day is None:
        day = datetime.fromtimestamp(now, timezone.utc).date().isoformat()
    start = int(datetime.strptime(day, '%Y-%m-%d').replace(tzinfo=timezone.utc).timestamp())
    overview = scheduling_admin.overview(
        scope.user_id, scope.organization_slug, calendar_id=calendar_id,
        start_at=start, end_at=start + 86400,
    )
    calendars = {item.id: item for item in overview.calendars}
    options = '<option value="">All calendars</option>' + ''.join(
        f'<option value="{item.id}" {"selected" if item.id == calendar_id else ""}>{escape(item.name)}</option>'
        for item in overview.calendars
    )
    rows = []
    for item in overview.appointments:
        calendar = calendars.get(item.calendar_id)
        zone = calendar.timezone if calendar else 'UTC'
        begins = scheduling_boundary.utc_epoch_to_local(item.start_at, zone)
        ends = scheduling_boundary.utc_epoch_to_local(item.end_at, zone)
        rows.append(
            '<article class="contact-panel">'
            f'<h2>Appointment #{item.id}</h2>'
            f'<p>{escape(calendar.name if calendar else "Archived calendar")} · {escape(item.status.replace("_", " ").title())}</p>'
            f'<p>{escape(begins.strftime("%b %d, %H:%M %Z"))} – {escape(ends.strftime("%b %d, %H:%M %Z"))}</p>'
            '</article>'
        )
    return tenant_auth.page(
        'Scheduling workspace',
        '<p><a href="/dashboard">← Dashboard</a></p>'
        + config_link + '<h1>Scheduling workspace</h1><p>Staff appointment agenda. Filter by UTC date; appointment times are shown in the calendar timezone.</p>'
        '<form method="get" action="/staff/scheduling" class="contact-panel">'
        f'<label>UTC date<input type="date" name="day" value="{escape(day)}" required></label>'
        f'<label>Calendar<select name="calendar">{options}</select></label>'
        '<button class="btn primary" type="submit">Show appointments</button></form>'
        f'<p>{len(rows)} appointments</p>'
        + (''.join(rows) or '<section class="contact-panel">No appointments for this date.</section>'),
        organization_slug=scope.organization_slug,
    )

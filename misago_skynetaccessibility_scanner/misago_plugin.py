"""
Misago Plugin Definition
========================
This file registers the Skynet Accessibility Scanner plugin with Misago.

Misago discovers plugins by looking for a ``misago_plugin.py`` (or
``misago_plugin/`` package) at the root of each installed Django app that is
also listed in ``INSTALLED_APPS``.  The ``MisagoPlugin`` class below is the
standard entry point.

Installation
------------
1. Add ``'misago_skynetaccessibility_scanner'`` to your project's
   ``INSTALLED_APPS`` (after ``'misago'`` and its dependencies).
2. Include the plugin's URLs in your admin URLconf (see README).
3. Run ``python manage.py migrate`` to create the settings table.
4. Restart the server — the *SkynetAccessibility Scanner* link appears in
   the Misago admin sidebar.
"""

from misago.plugins.plugin import MisagoPlugin  # noqa: F401 – re-exported


class MisagoPlugin:  # pylint: disable=too-few-public-methods
    """Metadata consumed by Misago's plugin loader."""

    #: Human-readable name shown in the Misago admin plugin list.
    name = "SkynetAccessibility Scanner"

    #: Short description.
    description = (
        "Scan, monitor, and identify website accessibility issues across "
        "WCAG 2.0, 2.1, 2.2, ADA, Section 508, EN 301 549, UK Equality Act, "
        "Australian DDA, and Canada ACA. Get simple issue highlights with "
        "recommended fixes."
    )

    #: Plugin author.
    author = "Skynet Technologies USA LLC"

    #: Contact e-mail.
    author_email = "developer3@skynettechnologies.com"

    #: Public homepage.
    url = "https://www.skynettechnologies.com"

    #: Semantic version string.
    version = "1.0.0"

    #: Django app label for this plugin.
    django_app = "misago_skynetaccessibility_scanner"

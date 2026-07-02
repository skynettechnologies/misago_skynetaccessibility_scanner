from django.urls import path
from django.utils.translation import pgettext_lazy

from ..views import scanner_dashboard


class MisagoAdminExtension:
    """
    Registers the Skynet Accessibility Scanner in Misago's admin sidebar
    and URL tree.  Misago's discoverer (misago.admin.discoverer) calls both
    methods automatically when the app is in INSTALLED_APPS.
    """

    def register_urlpatterns(self, urlpatterns):
        # Top-level namespace: /misago/admin/skynet-scanner/
        urlpatterns.namespace("skynet-scanner/", "skynet-scanner")
        urlpatterns.patterns(
            "skynet-scanner",
            path("", scanner_dashboard, name="index"),
        )

    def register_navigation_nodes(self, site):
        # Adds a top-level sidebar section with a chart icon
        site.add_node(
            name=pgettext_lazy("admin node", "SkynetAccessibility Scanner"),
            icon="fas fa-chart-bar",
            namespace="skynet-scanner",
        )

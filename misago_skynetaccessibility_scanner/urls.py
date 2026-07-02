"""
Fallback URL conf — only needed if you include this plugin's URLs manually
in a non-Misago urlconf (e.g. Django admin or a standalone project).

For Misago installations the URLs are registered automatically via
misago_skynetaccessibility_scanner/admin/__init__.py using Misago's
URLPatterns system — you do NOT need to include this file in urls.py.
"""
from django.urls import path
from . import views

app_name = 'misago_skynetaccessibility_scanner'

urlpatterns = [
    path('', views.scanner_dashboard, name='dashboard'),
]

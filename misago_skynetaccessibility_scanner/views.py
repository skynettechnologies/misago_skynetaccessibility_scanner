import ipaddress

from django.http import JsonResponse
from django.middleware.csrf import get_token
from django.shortcuts import redirect

from misago.admin.views import render as misago_admin_render
from misago.admin.views import protected_admin_view

from .models import MisagoSkynetScannerSettings


INVALID_HOSTS = {'localhost', '127.0.0.1', '::1', '0.0.0.0'}


def get_invalid_domain_message(host):
    base = f'"{host}" is not a valid domain. Please use your public domain name.'
    if host.lower() in INVALID_HOSTS:
        return base
    try:
        ip = ipaddress.ip_address(host)
        if ip.is_loopback or ip.is_private or ip.is_unspecified:
            return f'IP addresses and local hosts are not supported. {base}'
    except ValueError:
        pass
    return None


@protected_admin_view
def scanner_dashboard(request):
    """Misago admin panel view for the Skynet Accessibility Scanner."""
    scheme = 'https' if request.is_secure() else 'http'
    host   = request.get_host().split(':')[0]
    domain = f'{scheme}://{host}'

    invalid_domain_message = get_invalid_domain_message(host)
    cfg = MisagoSkynetScannerSettings.objects.first()

    if request.method == 'POST':
        domain_val = request.POST.get('website_domain', '').strip()
        if cfg:
            cfg.website_domain = domain_val
            cfg.save()
        return redirect(request.path)

    context = {
        'cfg':                    cfg,
        'domain':                 domain,
        'website_id':             cfg.website_id if cfg else '',
        'csrf_token':             get_token(request),
        'invalid_domain_message': invalid_domain_message,
        'active_tab':             'skynet_scanner',
    }
    return misago_admin_render(
        request,
        'misago_skynetaccessibility_scanner/dashboard.html',
        context,
    )

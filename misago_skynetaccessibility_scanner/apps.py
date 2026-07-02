from django.apps import AppConfig

class MisagoSkynetScannerConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'misago_skynetaccessibility_scanner'
    verbose_name = 'Skynet Accessibility Scanner'

    def ready(self):
        from django.db.models.signals import post_migrate
        post_migrate.connect(_create_default_settings, sender=self)


def _create_default_settings(sender, **kwargs):
    try:
        from .models import MisagoSkynetScannerSettings
        if not MisagoSkynetScannerSettings.objects.exists():
            MisagoSkynetScannerSettings.objects.create()
            print('[MisagoSkynetScanner] Default settings record created.')
    except Exception as e:
        print(f'[MisagoSkynetScanner] Could not create default settings: {e}')

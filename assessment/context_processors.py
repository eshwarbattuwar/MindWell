from django.conf import settings


def site_settings(request):
    """Expose common site-level settings to templates."""
    return {
        'site_name': getattr(settings, 'SITE_NAME', 'MindWell'),
    }



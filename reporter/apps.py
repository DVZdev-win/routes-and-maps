from django.apps import AppConfig


class ReporterConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'

    name = 'reporter'

    def ready(self):
        # This runs ONCE when Django starts — catches the OGR crash here forever
        try:
            from django.contrib.gis.utils import LayerMapping
            LayerMapping  # force import
        except Exception:
            # OGR failed — but we swallow it so the rest of Django starts
            pass
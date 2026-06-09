from django.apps import AppConfig


class SignalsDemoConfig(AppConfig):
    name = 'signals_demo'

    def ready(self):
        import signals_demo.signals

from django.apps import AppConfig

class CoursesConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'courses'
    verbose_name = 'Equip Africa Institute Courses'

    def ready(self):
        """Called when the app is ready"""
        # Import signals here if you have any
        # import courses.signals
        pass

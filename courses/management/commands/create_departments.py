from django.core.management.base import BaseCommand
from courses.models import Department

class Command(BaseCommand):
    help = 'Create departments for Equip Africa Institute'

    def handle(self, *args, **options):
        departments = [
            {
                'name': 'Business Studies',
                'slug': 'business-studies',
                'icon': 'fa-building',
                'description': 'Business Management, HR, Finance, Tourism, Maritime',
                'order': 1
            },
            {
                'name': 'ICT & Media',
                'slug': 'ict-media',
                'icon': 'fa-laptop',
                'description': 'ICT Technician, Cyber Security, Computer Science, Journalism',
                'order': 2
            },
            {
                'name': 'Health Sciences',
                'slug': 'health-sciences',
                'icon': 'fa-heartbeat',
                'description': 'Community Health, Theatre Technology, Nursing',
                'order': 3
            },
        ]
        
        for dept_data in departments:
            dept, created = Department.objects.get_or_create(
                slug=dept_data['slug'],
                defaults=dept_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created department: {dept.name}'))
            else:
                self.stdout.write(f'ℹ Department already exists: {dept.name}')
        
        self.stdout.write(self.style.SUCCESS(f'\n✅ Total departments: {Department.objects.count()}'))

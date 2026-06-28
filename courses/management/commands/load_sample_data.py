from django.core.management.base import BaseCommand
from django.db import transaction
from courses.models import Grade, Programme

class Command(BaseCommand):
    help = 'Load sample programme data for MKU TVET'

    @transaction.atomic
    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Loading sample data...'))
        
        # Create Grades
        grades_data = [
            {'name': 'C Plain', 'slug': 'c-plain'},
            {'name': 'C Minus', 'slug': 'c-minus'},
            {'name': 'D Plus', 'slug': 'd-plus'},
            {'name': 'KCPE+', 'slug': 'kcpe'},
        ]
        
        created_grades = []
        for grade_data in grades_data:
            grade, created = Grade.objects.get_or_create(
                slug=grade_data['slug'],
                defaults=grade_data
            )
            created_grades.append(grade)
            if created:
                self.stdout.write(f'  ✓ Created grade: {grade.name}')
            else:
                self.stdout.write(f'  ℹ Grade already exists: {grade.name}')
        
        # Create Programmes
        programmes_data = [
            {
                'name': 'Electrical Engineering (Power Option)',
                'slug': 'electrical-engineering-power',
                'grade_required': Grade.objects.get(slug='c-plain'),
                'level': 6,
                'cluster_grades': 'C in Maths, C- in Physics',
                'duration': '2 years',
                'fees': 'KES 32,000 per semester',
                'examining_body': 'KNEC',
                'requirements': 'KCSE C Plain with C in Maths',
                'video_url': 'https://sample-videos.com/video123/mp4/720/big_buck_bunny_720p_1mb.mp4',
                'is_active': True,
            },
            {
                'name': 'Building Technology',
                'slug': 'building-technology',
                'grade_required': Grade.objects.get(slug='c-plain'),
                'level': 5,
                'cluster_grades': 'C- in Maths, D+ in English',
                'duration': '18 months',
                'fees': 'KES 28,000 per semester',
                'examining_body': 'NITA',
                'requirements': 'KCSE C Plain',
                'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3',
                'is_active': True,
            },
            {
                'name': 'Business Management',
                'slug': 'business-management',
                'grade_required': Grade.objects.get(slug='c-minus'),
                'level': 4,
                'cluster_grades': 'C- in English, D+ in Maths',
                'duration': '1 year',
                'fees': 'KES 22,000 per semester',
                'examining_body': 'ABMA',
                'requirements': 'KCSE C- (Minus)',
                'video_url': 'https://sample-videos.com/video123/mp4/720/big_buck_bunny_720p_1mb.mp4',
                'is_active': True,
            },
            {
                'name': 'ICT Technician',
                'slug': 'ict-technician',
                'grade_required': Grade.objects.get(slug='d-plus'),
                'level': 4,
                'cluster_grades': 'D in Maths, D in English',
                'duration': '6 months',
                'fees': 'KES 18,000 total',
                'examining_body': 'NITA',
                'requirements': 'KCSE D+ or above',
                'audio_url': 'https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3',
                'is_active': True,
            },
            {
                'name': 'Artisan in Plumbing',
                'slug': 'artisan-plumbing',
                'grade_required': Grade.objects.get(slug='kcpe'),
                'level': 3,
                'cluster_grades': 'None (KCPE certificate)',
                'duration': '3 months',
                'fees': 'KES 12,000 total',
                'examining_body': 'NITA',
                'requirements': 'KCPE certificate + basic literacy',
                'video_url': 'https://sample-videos.com/video123/mp4/720/big_buck_bunny_720p_1mb.mp4',
                'is_active': True,
            },
        ]
        
        created_count = 0
        for prog_data in programmes_data:
            # Ensure grade_required is set correctly
            grade = prog_data.pop('grade_required')
            prog_data['grade_required'] = grade
            
            programme, created = Programme.objects.get_or_create(
                slug=prog_data['slug'],
                defaults=prog_data
            )
            if created:
                created_count += 1
                self.stdout.write(f'  ✓ Created programme: {programme.name}')
            else:
                self.stdout.write(f'  ℹ Programme already exists: {programme.name}')
        
        self.stdout.write(self.style.SUCCESS(f'\n Success! Created {len(created_grades)} grades and {created_count} new programmes.'))
        self.stdout.write(self.style.SUCCESS(f'Total programmes in database: {Programme.objects.count()}'))

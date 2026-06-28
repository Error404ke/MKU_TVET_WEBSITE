from django.core.management.base import BaseCommand
from courses.models import GalleryCategory, GalleryItem

class Command(BaseCommand):
    help = 'Create sample gallery data'

    def handle(self, *args, **options):
        # Create categories
        categories = [
            {
                'name': 'Campus Life',
                'slug': 'campus-life',
                'description': 'Photos and videos from campus activities',
                'order': 1
            },
            {
                'name': 'Student Activities',
                'slug': 'student-activities',
                'description': 'Student events, clubs, and activities',
                'order': 2
            },
            {
                'name': 'Graduation',
                'slug': 'graduation',
                'description': 'Graduation ceremonies and celebrations',
                'order': 3
            },
            {
                'name': 'Infrastructure',
                'slug': 'infrastructure',
                'description': 'Campus facilities and infrastructure',
                'order': 4
            },
        ]
        
        created_categories = []
        for cat_data in categories:
            cat, created = GalleryCategory.objects.get_or_create(
                slug=cat_data['slug'],
                defaults=cat_data
            )
            created_categories.append(cat)
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created category: {cat.name}'))
            else:
                self.stdout.write(f'ℹ Category already exists: {cat.name}')
        
        self.stdout.write(self.style.SUCCESS(f'\n✅ Total categories: {GalleryCategory.objects.count()}'))
        self.stdout.write(self.style.WARNING('\n⚠️ To add images, use the admin panel or upload files manually.'))
        self.stdout.write('   Admin URL: /admin/courses/galleryitem/add/')

from django.core.management.base import BaseCommand
from django.db import transaction
from courses.models import Grade, Programme, Department

class Command(BaseCommand):
    help = 'Import Equip Africa Institute courses from brochure'

    @transaction.atomic
    def handle(self, *args, **options):
        self.stdout.write('📚 Importing Equip Africa Institute courses...')
        
        # Create grades if they don't exist
        grades_data = [
            {'name': 'C Plain', 'slug': 'c-plain'},
            {'name': 'C Minus', 'slug': 'c-minus'},
            {'name': 'D Plain', 'slug': 'd-plain'},
            {'name': 'Any Grade', 'slug': 'any-grade'},
        ]
        
        grade_objects = {}
        for grade_data in grades_data:
            grade, created = Grade.objects.get_or_create(
                slug=grade_data['slug'],
                defaults={'name': grade_data['name']}
            )
            grade_objects[grade_data['name']] = grade
            if created:
                self.stdout.write(f'  ✓ Created grade: {grade.name}')
            else:
                self.stdout.write(f'  ℹ Grade already exists: {grade.name}')
        
        # Get departments
        departments = {
            dept.slug: dept for dept in Department.objects.all()
        }
        
        # Courses data with department mappings
        courses = [
            # DEPARTMENT OF BUSINESS STUDIES AND SOCIAL SCIENCES
            {
                'name': 'Diploma in Business Management',
                'slug': 'diploma-business-management',
                'grade_name': 'C Minus',
                'department_slug': 'business-studies',
                'level': 6,
                'cluster_grades': 'KCSE C-(minus) or Equivalent',
                'duration': '6 Terms',
                'fees': 'Kshs. 20,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE C-(minus) or an Equivalent Certificate recognized by KNQA',
            },
            {
                'name': 'Certificate in Business Management',
                'slug': 'certificate-business-management',
                'grade_name': 'D Plain',
                'department_slug': 'business-studies',
                'level': 4,
                'cluster_grades': 'KCSE D(Plain) or Equivalent',
                'duration': '3 Terms',
                'fees': 'Kshs. 18,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE D(Plain) or an Equivalent Certificate recognized by KNQA',
            },
            {
                'name': 'Artisan in Office Assistant',
                'slug': 'artisan-office-assistant',
                'grade_name': 'Any Grade',
                'department_slug': 'business-studies',
                'level': 3,
                'cluster_grades': 'KCSE Certificate (any grade)',
                'duration': '2 Terms',
                'fees': 'Kshs. 20,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE Certificate (any grade) or an Equivalent Artisan qualification recognized by KNQA',
            },
            {
                'name': 'Diploma in Human Resource Management',
                'slug': 'diploma-human-resource-management',
                'grade_name': 'C Minus',
                'department_slug': 'business-studies',
                'level': 6,
                'cluster_grades': 'KCSE C-(minus) or Equivalent',
                'duration': '6 Terms',
                'fees': 'Kshs. 20,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE C-(minus) or an Equivalent Certificate recognized by KNQA',
            },
            {
                'name': 'Certificate in Human Resource Management',
                'slug': 'certificate-human-resource-management',
                'grade_name': 'D Plain',
                'department_slug': 'business-studies',
                'level': 4,
                'cluster_grades': 'KCSE D(Plain) or Equivalent',
                'duration': '3 Terms',
                'fees': 'Kshs. 18,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE D(Plain) or an Equivalent Certificate recognized by KNQA',
            },
            {
                'name': 'Diploma in Banking and Finance',
                'slug': 'diploma-banking-finance',
                'grade_name': 'C Minus',
                'department_slug': 'business-studies',
                'level': 6,
                'cluster_grades': 'KCSE C-(minus) or Equivalent',
                'duration': '6 Terms',
                'fees': 'Kshs. 20,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE C-(minus) or an Equivalent Certificate recognized by KNQA',
            },
            {
                'name': 'Diploma in Social Work',
                'slug': 'diploma-social-work',
                'grade_name': 'C Minus',
                'department_slug': 'business-studies',
                'level': 6,
                'cluster_grades': 'KCSE C-(minus) or Equivalent',
                'duration': '6 Terms',
                'fees': 'Kshs. 20,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE C-(minus) or an Equivalent Certificate recognized by KNQA',
            },
            {
                'name': 'Certificate in Social Work',
                'slug': 'certificate-social-work',
                'grade_name': 'D Plain',
                'department_slug': 'business-studies',
                'level': 4,
                'cluster_grades': 'KCSE D(Plain) or Equivalent',
                'duration': '4 Terms',
                'fees': 'Kshs. 20,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE D(Plain) or an Equivalent Certificate recognized by KNQA',
            },
            {
                'name': 'Artisan in Social Work',
                'slug': 'artisan-social-work',
                'grade_name': 'Any Grade',
                'department_slug': 'business-studies',
                'level': 3,
                'cluster_grades': 'KCSE Certificate (any grade)',
                'duration': '2 Terms',
                'fees': 'Kshs. 20,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE Certificate (any grade) or an Equivalent Artisan qualification recognized by KNQA',
            },
            {
                'name': 'Diploma in Tourism and Travel Management',
                'slug': 'diploma-tourism-travel-management',
                'grade_name': 'C Minus',
                'department_slug': 'business-studies',
                'level': 6,
                'cluster_grades': 'KCSE C-(minus) or Equivalent',
                'duration': '6 Terms',
                'fees': 'Kshs. 20,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE C-(minus) or an Equivalent Certificate recognized by KNQA',
            },
            {
                'name': 'Certificate in Tourism and Travel Management',
                'slug': 'certificate-tourism-travel-management',
                'grade_name': 'D Plain',
                'department_slug': 'business-studies',
                'level': 4,
                'cluster_grades': 'KCSE D(Plain) or Equivalent',
                'duration': '3 Terms',
                'fees': 'Kshs. 20,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE D(Plain) or an Equivalent Certificate recognized by KNQA',
            },
            {
                'name': 'Diploma in Criminal Justice Management',
                'slug': 'diploma-criminal-justice-management',
                'grade_name': 'C Minus',
                'department_slug': 'business-studies',
                'level': 6,
                'cluster_grades': 'KCSE C-(minus) or Equivalent',
                'duration': '6 Terms',
                'fees': 'Kshs. 18,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE C-(minus) or an Equivalent Certificate recognized by KNQA',
            },
            {
                'name': 'Certificate in Maritime Transport and Logistics Management',
                'slug': 'certificate-maritime-transport-logistics',
                'grade_name': 'D Plain',
                'department_slug': 'business-studies',
                'level': 6,
                'cluster_grades': 'KCSE D(Plain) or Equivalent',
                'duration': '6 Terms',
                'fees': 'Kshs. 40,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE D(Plain) or an Equivalent Certificate recognized by KNQA',
            },
            
            # DEPARTMENT OF ICT AND MEDIA
            {
                'name': 'Diploma in ICT Technician',
                'slug': 'diploma-ict-technician',
                'grade_name': 'C Minus',
                'department_slug': 'ict-media',
                'level': 6,
                'cluster_grades': 'KCSE C-(minus) or Equivalent',
                'duration': '6 Terms',
                'fees': 'Kshs. 20,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE C-(minus) or an Equivalent Certificate recognized by KNQA',
            },
            {
                'name': 'Certificate in ICT Technician',
                'slug': 'certificate-ict-technician',
                'grade_name': 'D Plain',
                'department_slug': 'ict-media',
                'level': 4,
                'cluster_grades': 'KCSE D(Plain) or Equivalent',
                'duration': '4 Terms',
                'fees': 'Kshs. 20,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE D(Plain) or an Equivalent Certificate recognized by KNQA',
            },
            {
                'name': 'Artisan in ICT Technician',
                'slug': 'artisan-ict-technician',
                'grade_name': 'Any Grade',
                'department_slug': 'ict-media',
                'level': 3,
                'cluster_grades': 'KCSE Certificate (any grade)',
                'duration': '2 Terms',
                'fees': 'Kshs. 20,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE Certificate (any grade) or an Equivalent Artisan qualification recognized by KNQA',
            },
            {
                'name': 'Diploma in Cyber Security',
                'slug': 'diploma-cyber-security',
                'grade_name': 'C Minus',
                'department_slug': 'ict-media',
                'level': 5,
                'cluster_grades': 'KCSE C-(minus) or Equivalent',
                'duration': '5 Terms',
                'fees': 'Kshs. 20,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE C-(minus) or an Equivalent Certificate recognized by KNQA',
            },
            {
                'name': 'Certificate in Cyber Security',
                'slug': 'certificate-cyber-security',
                'grade_name': 'D Plain',
                'department_slug': 'ict-media',
                'level': 4,
                'cluster_grades': 'KCSE D(Plain) or Equivalent',
                'duration': '3 Terms',
                'fees': 'Kshs. 20,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE D(Plain) or an Equivalent Certificate recognized by KNQA',
            },
            {
                'name': 'Diploma in Computer Science',
                'slug': 'diploma-computer-science',
                'grade_name': 'C Minus',
                'department_slug': 'ict-media',
                'level': 6,
                'cluster_grades': 'KCSE C-(minus) or Equivalent',
                'duration': '6 Terms',
                'fees': 'Kshs. 20,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE C-(minus) or an Equivalent Certificate recognized by KNQA',
            },
            {
                'name': 'Diploma in Broadcast Journalism',
                'slug': 'diploma-broadcast-journalism',
                'grade_name': 'C Minus',
                'department_slug': 'ict-media',
                'level': 6,
                'cluster_grades': 'KCSE C-(minus) or Equivalent',
                'duration': '6 Terms',
                'fees': 'Kshs. 20,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE C-(minus) or an Equivalent Certificate recognized by KNQA',
            },
            
            # DEPARTMENT OF HEALTH SCIENCES
            {
                'name': 'Diploma in Community Health',
                'slug': 'diploma-community-health',
                'grade_name': 'C Minus',
                'department_slug': 'health-sciences',
                'level': 6,
                'cluster_grades': 'KCSE C- or its equivalent',
                'duration': '6 Terms',
                'fees': 'Kshs. 20,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE C- or its equivalent or a certificate from a recognised institution',
            },
            {
                'name': 'Certificate in Community Health',
                'slug': 'certificate-community-health',
                'grade_name': 'D Plain',
                'department_slug': 'health-sciences',
                'level': 4,
                'cluster_grades': 'KCSE D(Plain) or Equivalent',
                'duration': '4 Terms',
                'fees': 'Kshs. 18,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE D(Plain) or an Equivalent Certificate recognized by KNQA',
            },
            {
                'name': 'Artisan in Community Health',
                'slug': 'artisan-community-health',
                'grade_name': 'Any Grade',
                'department_slug': 'health-sciences',
                'level': 3,
                'cluster_grades': 'KCSE Certificate (any grade)',
                'duration': '2 Terms',
                'fees': 'Kshs. 18,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE Certificate (any grade) or an Equivalent Artisan qualification recognized by KNQA',
            },
            {
                'name': 'Diploma in Perioperative Theatre Technology',
                'slug': 'diploma-perioperative-theatre-technology',
                'grade_name': 'C Minus',
                'department_slug': 'health-sciences',
                'level': 6,
                'cluster_grades': 'KCSE C-(minus) or Equivalent',
                'duration': '6 Terms',
                'fees': 'Kshs. 30,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE C-(minus) or an Equivalent Certificate recognized by KNQA',
            },
            {
                'name': 'Certificate in Perioperative Theatre Technology',
                'slug': 'certificate-perioperative-theatre-technology',
                'grade_name': 'D Plain',
                'department_slug': 'health-sciences',
                'level': 4,
                'cluster_grades': 'KCSE D(Plain) or Equivalent',
                'duration': '4 Terms',
                'fees': 'Kshs. 25,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE D(Plain) or an Equivalent Certificate recognized by KNQA',
            },
            {
                'name': 'Diploma in Kenya Registered Community Health Nursing',
                'slug': 'diploma-krchn',
                'grade_name': 'C Plain',
                'department_slug': 'health-sciences',
                'level': 6,
                'cluster_grades': 'C (plain) in English/Kiswahili, C (plain) in Biology, C-(minus) in Chemistry/Mathematics/Physics',
                'duration': '9 Terms',
                'fees': 'Kshs. 45,000 per term',
                'examining_body': 'KNQA',
                'requirements': 'KCSE Mean Grade C (plain), and C (plain) in English/Kiswahili, C (plain) in Biology, C-(minus) in Chemistry/Mathematics/Physics',
            },
        ]
        
        # Import courses
        created_count = 0
        for course in courses:
            grade_name = course.pop('grade_name')
            department_slug = course.pop('department_slug')
            grade = grade_objects.get(grade_name)
            department = departments.get(department_slug)
            
            if not grade:
                self.stdout.write(self.style.WARNING(f'  ⚠ Grade "{grade_name}" not found for {course["name"]}'))
                continue
            
            programme, created = Programme.objects.get_or_create(
                slug=course['slug'],
                defaults={
                    'name': course['name'],
                    'grade_required': grade,
                    'department': department,
                    'level': course['level'],
                    'cluster_grades': course['cluster_grades'],
                    'duration': course['duration'],
                    'fees': course['fees'],
                    'examining_body': course['examining_body'],
                    'requirements': course['requirements'],
                    'is_active': True,
                }
            )
            
            if created:
                created_count += 1
                self.stdout.write(self.style.SUCCESS(f'  ✓ Added: {course["name"]}'))
            else:
                self.stdout.write(f'  ℹ Already exists: {course["name"]}')
        
        self.stdout.write(self.style.SUCCESS(f'\n✅ Successfully added {created_count} new courses!'))
        self.stdout.write(self.style.SUCCESS(f'📊 Total courses in database: {Programme.objects.count()}'))

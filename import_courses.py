import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mku_tvet_project.settings')
django.setup()

from courses.models import Grade, Programme

# Get or create grades
grades = {
    'C Plain': Grade.objects.get_or_create(name='C Plain', slug='c-plain')[0],
    'C Minus': Grade.objects.get_or_create(name='C Minus', slug='c-minus')[0],
    'D Plain': Grade.objects.get_or_create(name='D Plain', slug='d-plain')[0],
    'Any Grade': Grade.objects.get_or_create(name='Any Grade', slug='any-grade')[0],
}

print("Grades ready:", [g.name for g in grades.values()])

# Courses data organized by department
courses = [
    # DEPARTMENT OF BUSINESS STUDIES AND SOCIAL SCIENCES
    {
        'name': 'Diploma in Business Management',
        'slug': 'diploma-business-management',
        'grade': 'C Minus',
        'level': 6,
        'cluster_grades': 'KCSE C-(minus) or Equivalent',
        'duration': '6 Terms',
        'fees': 'Kshs. 20,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE C-(minus) or an Equivalent Certificate recognized by KNQA',
        'department': 'Business Studies'
    },
    {
        'name': 'Certificate in Business Management',
        'slug': 'certificate-business-management',
        'grade': 'D Plain',
        'level': 4,
        'cluster_grades': 'KCSE D(Plain) or Equivalent',
        'duration': '3 Terms',
        'fees': 'Kshs. 18,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE D(Plain) or an Equivalent Certificate recognized by KNQA',
        'department': 'Business Studies'
    },
    {
        'name': 'Artisan in Office Assistant',
        'slug': 'artisan-office-assistant',
        'grade': 'Any Grade',
        'level': 3,
        'cluster_grades': 'KCSE Certificate (any grade)',
        'duration': '2 Terms',
        'fees': 'Kshs. 20,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE Certificate (any grade) or an Equivalent Artisan qualification recognized by KNQA',
        'department': 'Business Studies'
    },
    {
        'name': 'Diploma in Human Resource Management',
        'slug': 'diploma-human-resource-management',
        'grade': 'C Minus',
        'level': 6,
        'cluster_grades': 'KCSE C-(minus) or Equivalent',
        'duration': '6 Terms',
        'fees': 'Kshs. 20,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE C-(minus) or an Equivalent Certificate recognized by KNQA',
        'department': 'Business Studies'
    },
    {
        'name': 'Certificate in Human Resource Management',
        'slug': 'certificate-human-resource-management',
        'grade': 'D Plain',
        'level': 4,
        'cluster_grades': 'KCSE D(Plain) or Equivalent',
        'duration': '3 Terms',
        'fees': 'Kshs. 18,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE D(Plain) or an Equivalent Certificate recognized by KNQA',
        'department': 'Business Studies'
    },
    {
        'name': 'Diploma in Banking and Finance',
        'slug': 'diploma-banking-finance',
        'grade': 'C Minus',
        'level': 6,
        'cluster_grades': 'KCSE C-(minus) or Equivalent',
        'duration': '6 Terms',
        'fees': 'Kshs. 20,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE C-(minus) or an Equivalent Certificate recognized by KNQA',
        'department': 'Business Studies'
    },
    {
        'name': 'Diploma in Social Work',
        'slug': 'diploma-social-work',
        'grade': 'C Minus',
        'level': 6,
        'cluster_grades': 'KCSE C-(minus) or Equivalent',
        'duration': '6 Terms',
        'fees': 'Kshs. 20,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE C-(minus) or an Equivalent Certificate recognized by KNQA',
        'department': 'Social Sciences'
    },
    {
        'name': 'Certificate in Social Work',
        'slug': 'certificate-social-work',
        'grade': 'D Plain',
        'level': 4,
        'cluster_grades': 'KCSE D(Plain) or Equivalent',
        'duration': '4 Terms',
        'fees': 'Kshs. 20,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE D(Plain) or an Equivalent Certificate recognized by KNQA',
        'department': 'Social Sciences'
    },
    {
        'name': 'Artisan in Social Work',
        'slug': 'artisan-social-work',
        'grade': 'Any Grade',
        'level': 3,
        'cluster_grades': 'KCSE Certificate (any grade)',
        'duration': '2 Terms',
        'fees': 'Kshs. 20,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE Certificate (any grade) or an Equivalent Artisan qualification recognized by KNQA',
        'department': 'Social Sciences'
    },
    {
        'name': 'Diploma in Tourism and Travel Management',
        'slug': 'diploma-tourism-travel-management',
        'grade': 'C Minus',
        'level': 6,
        'cluster_grades': 'KCSE C-(minus) or Equivalent',
        'duration': '6 Terms',
        'fees': 'Kshs. 20,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE C-(minus) or an Equivalent Certificate recognized by KNQA',
        'department': 'Business Studies'
    },
    {
        'name': 'Certificate in Tourism and Travel Management',
        'slug': 'certificate-tourism-travel-management',
        'grade': 'D Plain',
        'level': 4,
        'cluster_grades': 'KCSE D(Plain) or Equivalent',
        'duration': '3 Terms',
        'fees': 'Kshs. 20,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE D(Plain) or an Equivalent Certificate recognized by KNQA',
        'department': 'Business Studies'
    },
    {
        'name': 'Diploma in Criminal Justice Management',
        'slug': 'diploma-criminal-justice-management',
        'grade': 'C Minus',
        'level': 6,
        'cluster_grades': 'KCSE C-(minus) or Equivalent',
        'duration': '6 Terms',
        'fees': 'Kshs. 18,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE C-(minus) or an Equivalent Certificate recognized by KNQA',
        'department': 'Social Sciences'
    },
    {
        'name': 'Certificate in Maritime Transport and Logistics Management',
        'slug': 'certificate-maritime-transport-logistics',
        'grade': 'D Plain',
        'level': 6,
        'cluster_grades': 'KCSE D(Plain) or Equivalent',
        'duration': '6 Terms',
        'fees': 'Kshs. 40,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE D(Plain) or an Equivalent Certificate recognized by KNQA',
        'department': 'Business Studies'
    },
    
    # DEPARTMENT OF ICT AND MEDIA
    {
        'name': 'Diploma in ICT Technician',
        'slug': 'diploma-ict-technician',
        'grade': 'C Minus',
        'level': 6,
        'cluster_grades': 'KCSE C-(minus) or Equivalent',
        'duration': '6 Terms',
        'fees': 'Kshs. 20,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE C-(minus) or an Equivalent Certificate recognized by KNQA',
        'department': 'ICT'
    },
    {
        'name': 'Certificate in ICT Technician',
        'slug': 'certificate-ict-technician',
        'grade': 'D Plain',
        'level': 4,
        'cluster_grades': 'KCSE D(Plain) or Equivalent',
        'duration': '4 Terms',
        'fees': 'Kshs. 20,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE D(Plain) or an Equivalent Certificate recognized by KNQA',
        'department': 'ICT'
    },
    {
        'name': 'Artisan in ICT Technician',
        'slug': 'artisan-ict-technician',
        'grade': 'Any Grade',
        'level': 3,
        'cluster_grades': 'KCSE Certificate (any grade)',
        'duration': '2 Terms',
        'fees': 'Kshs. 20,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE Certificate (any grade) or an Equivalent Artisan qualification recognized by KNQA',
        'department': 'ICT'
    },
    {
        'name': 'Diploma in Cyber Security',
        'slug': 'diploma-cyber-security',
        'grade': 'C Minus',
        'level': 5,
        'cluster_grades': 'KCSE C-(minus) or Equivalent',
        'duration': '5 Terms',
        'fees': 'Kshs. 20,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE C-(minus) or an Equivalent Certificate recognized by KNQA',
        'department': 'ICT'
    },
    {
        'name': 'Certificate in Cyber Security',
        'slug': 'certificate-cyber-security',
        'grade': 'D Plain',
        'level': 4,
        'cluster_grades': 'KCSE D(Plain) or Equivalent',
        'duration': '3 Terms',
        'fees': 'Kshs. 20,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE D(Plain) or an Equivalent Certificate recognized by KNQA',
        'department': 'ICT'
    },
    {
        'name': 'Diploma in Computer Science',
        'slug': 'diploma-computer-science',
        'grade': 'C Minus',
        'level': 6,
        'cluster_grades': 'KCSE C-(minus) or Equivalent',
        'duration': '6 Terms',
        'fees': 'Kshs. 20,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE C-(minus) or an Equivalent Certificate recognized by KNQA',
        'department': 'ICT'
    },
    {
        'name': 'Diploma in Broadcast Journalism',
        'slug': 'diploma-broadcast-journalism',
        'grade': 'C Minus',
        'level': 6,
        'cluster_grades': 'KCSE C-(minus) or Equivalent',
        'duration': '6 Terms',
        'fees': 'Kshs. 20,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE C-(minus) or an Equivalent Certificate recognized by KNQA',
        'department': 'Media'
    },
    
    # DEPARTMENT OF HEALTH SCIENCES
    {
        'name': 'Diploma in Community Health',
        'slug': 'diploma-community-health',
        'grade': 'C Minus',
        'level': 6,
        'cluster_grades': 'KCSE C- or its equivalent',
        'duration': '6 Terms',
        'fees': 'Kshs. 20,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE C- or its equivalent or a certificate from a recognised institution',
        'department': 'Health Sciences'
    },
    {
        'name': 'Certificate in Community Health',
        'slug': 'certificate-community-health',
        'grade': 'D Plain',
        'level': 4,
        'cluster_grades': 'KCSE D(Plain) or Equivalent',
        'duration': '4 Terms',
        'fees': 'Kshs. 18,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE D(Plain) or an Equivalent Certificate recognized by KNQA',
        'department': 'Health Sciences'
    },
    {
        'name': 'Artisan in Community Health',
        'slug': 'artisan-community-health',
        'grade': 'Any Grade',
        'level': 3,
        'cluster_grades': 'KCSE Certificate (any grade)',
        'duration': '2 Terms',
        'fees': 'Kshs. 18,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE Certificate (any grade) or an Equivalent Artisan qualification recognized by KNQA',
        'department': 'Health Sciences'
    },
    {
        'name': 'Diploma in Perioperative Theatre Technology',
        'slug': 'diploma-perioperative-theatre-technology',
        'grade': 'C Minus',
        'level': 6,
        'cluster_grades': 'KCSE C-(minus) or Equivalent',
        'duration': '6 Terms',
        'fees': 'Kshs. 30,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE C-(minus) or an Equivalent Certificate recognized by KNQA',
        'department': 'Health Sciences'
    },
    {
        'name': 'Certificate in Perioperative Theatre Technology',
        'slug': 'certificate-perioperative-theatre-technology',
        'grade': 'D Plain',
        'level': 4,
        'cluster_grades': 'KCSE D(Plain) or Equivalent',
        'duration': '4 Terms',
        'fees': 'Kshs. 25,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE D(Plain) or an Equivalent Certificate recognized by KNQA',
        'department': 'Health Sciences'
    },
    {
        'name': 'Diploma in Kenya Registered Community Health Nursing',
        'slug': 'diploma-krchn',
        'grade': 'C Plain',
        'level': 6,
        'cluster_grades': 'C (plain) in English/Kiswahili, C (plain) in Biology, C-(minus) in Chemistry/Mathematics/Physics',
        'duration': '9 Terms',
        'fees': 'Kshs. 45,000 per term',
        'examining_body': 'KNQA',
        'requirements': 'KCSE Mean Grade C (plain), and C (plain) in English/Kiswahili, C (plain) in Biology, C-(minus) in Chemistry/Mathematics/Physics',
        'department': 'Health Sciences'
    },
]

# Import courses
count = 0
for course_data in courses:
    grade_name = course_data.pop('grade')
    grade = grades[grade_name]
    
    programme, created = Programme.objects.get_or_create(
        slug=course_data['slug'],
        defaults={
            'name': course_data['name'],
            'grade_required': grade,
            'level': course_data['level'],
            'cluster_grades': course_data['cluster_grades'],
            'duration': course_data['duration'],
            'fees': course_data['fees'],
            'examining_body': course_data['examining_body'],
            'requirements': course_data['requirements'],
            'is_active': True,
        }
    )
    if created:
        count += 1
        print(f"✓ Added: {course_data['name']} ({course_data['department']})")
    else:
        print(f"ℹ Already exists: {course_data['name']}")

print(f"\n✅ Successfully added {count} new courses!")
print(f"📊 Total courses in database: {Programme.objects.count()}")

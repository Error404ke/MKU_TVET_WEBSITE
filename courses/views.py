from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Count
from django.http import FileResponse
import mimetypes
from .models import (
    Grade, Programme, Slide, Department, 
    GalleryCategory, GalleryItem,
    UpdateCategory, LatestUpdate, Prospectus
)

def home(request):
    """Homepage with slideshow, grades, and departments"""
    # Get active slides - ordered by order field
    slides = Slide.objects.filter(is_active=True).order_by('order')
    
    # Get grades with programmes
    grades = Grade.objects.annotate(
        programme_count=Count('programmes')
    ).filter(programme_count__gt=0)
    
    # Get departments with programme counts
    departments = Department.objects.annotate(
        programme_count=Count('programmes')
    ).filter(programme_count__gt=0)
    
    context = {
        'grades': grades,
        'slides': slides,
        'departments': departments,
        'total_courses': Programme.objects.filter(is_active=True).count(),
        'total_grades': grades.count(),
        'total_departments': departments.count(),
        'page_title': 'Equip Africa Institute - TVET Courses'
    }
    return render(request, 'courses/home.html', context)

def grade_programmes(request, grade_slug):
    """Show programmes filtered by selected grade"""
    grade = get_object_or_404(Grade, slug=grade_slug)
    programmes = Programme.objects.filter(
        grade_required=grade,
        is_active=True
    )
    
    context = {
        'grade': grade,
        'programmes': programmes,
        'page_title': f'{grade.name} Programmes'
    }
    return render(request, 'courses/grade_programmes.html', context)

def department_programmes(request, department_slug):
    """Show programmes filtered by department"""
    department = get_object_or_404(Department, slug=department_slug)
    programmes = Programme.objects.filter(
        department=department,
        is_active=True
    )
    
    context = {
        'department': department,
        'programmes': programmes,
        'page_title': f'{department.name} Programmes'
    }
    return render(request, 'courses/department_programmes.html', context)

def programme_detail(request, programme_slug):
    """Show detailed information about a specific programme"""
    programme = get_object_or_404(Programme, slug=programme_slug, is_active=True)
    
    context = {
        'programme': programme,
        'page_title': programme.name
    }
    return render(request, 'courses/programme_detail.html', context)

def gallery(request):
    """Gallery page showing all media items"""
    categories = GalleryCategory.objects.all()
    items = GalleryItem.objects.filter(is_active=True).order_by('order', '-created_at')
    
    context = {
        'categories': categories,
        'items': items,
        'page_title': 'Gallery'
    }
    return render(request, 'courses/gallery.html', context)

def gallery_category(request, category_slug):
    """Gallery page filtered by category"""
    category = get_object_or_404(GalleryCategory, slug=category_slug)
    items = GalleryItem.objects.filter(
        category=category,
        is_active=True
    ).order_by('order', '-created_at')
    
    context = {
        'category': category,
        'items': items,
        'page_title': f'{category.name} Gallery'
    }
    return render(request, 'courses/gallery_category.html', context)

def updates(request):
    """Latest updates page"""
    categories = UpdateCategory.objects.all()
    updates = LatestUpdate.objects.filter(is_active=True).order_by('-is_featured', '-created_at')
    
    context = {
        'categories': categories,
        'updates': updates,
        'page_title': 'Latest Updates'
    }
    return render(request, 'courses/updates.html', context)

def update_detail(request, slug):
    """Single update detail page"""
    update = get_object_or_404(LatestUpdate, slug=slug, is_active=True)
    
    context = {
        'update': update,
        'page_title': update.title
    }
    return render(request, 'courses/update_detail.html', context)

def prospectus_list(request):
    """Prospectus download page"""
    prospectus = Prospectus.objects.filter(is_active=True).order_by('order')
    
    context = {
        'prospectus': prospectus,
        'page_title': 'Prospectus'
    }
    return render(request, 'courses/prospectus.html', context)

def download_prospectus(request, id):
    """Track and download prospectus"""
    prospectus = get_object_or_404(Prospectus, id=id, is_active=True)
    prospectus.download_count += 1
    prospectus.save()
    
    if prospectus.file:
        response = FileResponse(
            prospectus.file.open('rb'), 
            content_type=mimetypes.guess_type(prospectus.file.path)[0] or 'application/octet-stream'
        )
        response['Content-Disposition'] = f'attachment; filename="{prospectus.file.name.split("/")[-1]}"'
        return response
    return redirect('courses:prospectus_list')

def contact(request):
    """Contact and social media page"""
    context = {
        'page_title': 'Contact Us',
        'phone_number': '0799178004',
    }
    return render(request, 'courses/contact.html', context)

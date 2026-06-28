from django.contrib import admin
from django.utils.html import mark_safe
from .models import Grade, Programme, Slide, Department, GalleryCategory, GalleryItem

@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'programme_count']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']
    
    def programme_count(self, obj):
        return obj.programmes.count()
    programme_count.short_description = 'Programmes'

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'order']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']

@admin.register(Programme)
class ProgrammeAdmin(admin.ModelAdmin):
    list_display = ['name', 'grade_required', 'department', 'level', 'examining_body', 'is_active']
    list_filter = ['grade_required', 'department', 'level', 'examining_body', 'is_active']
    search_fields = ['name', 'requirements', 'cluster_grades']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['created_at', 'updated_at']

@admin.register(Slide)
class SlideAdmin(admin.ModelAdmin):
    list_display = ['title', 'order', 'is_active', 'image_preview']
    list_filter = ['is_active']
    search_fields = ['title', 'subtitle']
    ordering = ['order']
    
    def image_preview(self, obj):
        if obj.image and hasattr(obj.image, 'url'):
            return mark_safe(f'<img src="{obj.image.url}" width="100" height="60" style="object-fit:cover; border-radius:4px;" />')
        return "No Image"
    image_preview.short_description = 'Preview'

@admin.register(GalleryCategory)
class GalleryCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'order']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']

@admin.register(GalleryItem)
class GalleryItemAdmin(admin.ModelAdmin):
    list_display = ['title', 'media_type', 'category', 'order', 'is_active', 'image_preview']
    list_filter = ['media_type', 'category', 'is_active']
    search_fields = ['title', 'description']
    ordering = ['order', '-created_at']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        (None, {
            'fields': ('title', 'description', 'media_type', 'category')
        }),
        ('Media', {
            'fields': ('image', 'video_url')
        }),
        ('Display Settings', {
            'fields': ('order', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def image_preview(self, obj):
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" width="80" height="50" style="object-fit:cover; border-radius:4px;" />')
        if obj.video_url:
            return mark_safe('<span class="badge bg-info">🎥 Video</span>')
        return "No Media"
    image_preview.short_description = 'Preview'

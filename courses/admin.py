from django.contrib import admin
from django.utils.html import mark_safe
from .models import (
    Grade, Programme, Slide, Department, 
    GalleryCategory, GalleryItem,
    UpdateCategory, LatestUpdate, Prospectus
)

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

@admin.register(UpdateCategory)
class UpdateCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'order']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']

@admin.register(LatestUpdate)
class LatestUpdateAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'is_featured', 'is_active', 'created_at']
    list_filter = ['category', 'is_featured', 'is_active']
    search_fields = ['title', 'content']
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        (None, {
            'fields': ('title', 'slug', 'category', 'content')
        }),
        ('Media & Links', {
            'fields': ('image', 'link_url')
        }),
        ('Display Settings', {
            'fields': ('is_featured', 'is_active', 'order')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(Prospectus)
class ProspectusAdmin(admin.ModelAdmin):
    list_display = ['title', 'file_preview', 'file_size_display', 'download_count', 'is_active', 'order']
    list_filter = ['is_active']
    search_fields = ['title', 'description']
    ordering = ['order', 'title']
    readonly_fields = ['download_count', 'created_at', 'updated_at', 'file_size_display']
    fieldsets = (
        (None, {
            'fields': ('title', 'description', 'file')
        }),
        ('Display Settings', {
            'fields': ('icon', 'order', 'is_active')
        }),
        ('Statistics', {
            'fields': ('download_count', 'file_size_display', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def file_preview(self, obj):
        if obj.file:
            return mark_safe(f'<span class="badge bg-primary"><i class="fas {obj.icon}"></i> {obj.get_file_size()}</span>')
        return "No File"
    file_preview.short_description = 'File'
    
    def file_size_display(self, obj):
        return obj.get_file_size()
    file_size_display.short_description = 'File Size'

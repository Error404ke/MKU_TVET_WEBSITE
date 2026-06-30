from django.db import models

class Grade(models.Model):
    """Mean grades available"""
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


class Department(models.Model):
    """Department categories for programmes"""
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)
    icon = models.CharField(max_length=50, blank=True, help_text="Font Awesome icon class")
    description = models.TextField(blank=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']
        verbose_name = 'Department'
        verbose_name_plural = 'Departments'

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('courses:department_programmes', args=[self.slug])


class Programme(models.Model):
    """Course/Programme offered"""
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    grade_required = models.ForeignKey(
        Grade, 
        on_delete=models.CASCADE,
        related_name='programmes'
    )
    department = models.ForeignKey(
        Department,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='programmes'
    )
    level = models.IntegerField(choices=[
        (3, 'Level 3'),
        (4, 'Level 4'),
        (5, 'Level 5'),
        (6, 'Level 6'),
    ])
    cluster_grades = models.CharField(max_length=200)
    duration = models.CharField(max_length=100)
    fees = models.CharField(max_length=100)
    examining_body = models.CharField(max_length=100)
    requirements = models.TextField()
    video_url = models.URLField(blank=True, null=True)
    audio_url = models.URLField(blank=True, null=True)
    image = models.ImageField(upload_to='programmes/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} (Level {self.level})"

    class Meta:
        ordering = ['level', 'name']

    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('courses:programme_detail', args=[self.slug])


class Slide(models.Model):
    """Slideshow images for the homepage"""
    title = models.CharField(max_length=200, blank=True)
    subtitle = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to='slides/')
    link_url = models.URLField(blank=True, null=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Slide'
        verbose_name_plural = 'Slides'

    def __str__(self):
        return self.title or f"Slide {self.order}"

    def image_preview(self):
        from django.utils.html import mark_safe
        if self.image:
            return mark_safe(f'<img src="{self.image.url}" width="150" height="100" />')
        return "No Image"
    image_preview.short_description = 'Preview'


class GalleryCategory(models.Model):
    """Categories for gallery items"""
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']
        verbose_name = 'Gallery Category'
        verbose_name_plural = 'Gallery Categories'

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('courses:gallery_category', args=[self.slug])


class GalleryItem(models.Model):
    """Individual gallery items (images and videos)"""
    MEDIA_TYPES = [
        ('image', 'Image'),
        ('video', 'Video'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    media_type = models.CharField(max_length=10, choices=MEDIA_TYPES, default='image')
    image = models.ImageField(upload_to='gallery/images/', blank=True, null=True)
    video_url = models.URLField(blank=True, null=True, help_text="YouTube or Vimeo URL")
    category = models.ForeignKey(
        GalleryCategory,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='items'
    )
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', '-created_at']
        verbose_name = 'Gallery Item'
        verbose_name_plural = 'Gallery Items'

    def __str__(self):
        return self.title

    def get_media_url(self):
        if self.media_type == 'image' and self.image:
            return self.image.url
        elif self.media_type == 'video' and self.video_url:
            return self.video_url
        return None

    def get_embed_url(self):
        """Convert YouTube/Vimeo URL to embed URL"""
        if not self.video_url:
            return None
        
        # YouTube
        if 'youtube.com' in self.video_url or 'youtu.be' in self.video_url:
            video_id = self.video_url.split('v=')[-1].split('&')[0]
            if 'youtu.be' in self.video_url:
                video_id = self.video_url.split('/')[-1]
            return f'https://www.youtube.com/embed/{video_id}'
        
        # Vimeo
        if 'vimeo.com' in self.video_url:
            video_id = self.video_url.split('/')[-1]
            return f'https://player.vimeo.com/video/{video_id}'
        
        return self.video_url

    def image_preview(self):
        from django.utils.html import mark_safe
        if self.image:
            return mark_safe(f'<img src="{self.image.url}" width="100" height="60" style="object-fit:cover; border-radius:4px;" />')
        if self.video_url:
            return mark_safe(f'<span class="badge bg-info">🎥 Video</span>')
        return "No Media"
    image_preview.short_description = 'Preview'


class UpdateCategory(models.Model):
    """Categories for latest updates/news"""
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']
        verbose_name = 'Update Category'
        verbose_name_plural = 'Update Categories'

    def __str__(self):
        return self.name


class LatestUpdate(models.Model):
    """Latest news and updates"""
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    category = models.ForeignKey(
        UpdateCategory,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='updates'
    )
    content = models.TextField()
    image = models.ImageField(upload_to='updates/', blank=True, null=True)
    link_url = models.URLField(blank=True, null=True, help_text="Optional external link")
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Latest Update'
        verbose_name_plural = 'Latest Updates'

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('courses:update_detail', args=[self.slug])


class Prospectus(models.Model):
    """Prospectus documents for download"""
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    file = models.FileField(upload_to='prospectus/')
    icon = models.CharField(max_length=50, default='fa-file-pdf', help_text="Font Awesome icon")
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0)
    download_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'title']
        verbose_name = 'Prospectus'
        verbose_name_plural = 'Prospectus'

    def __str__(self):
        return self.title

    def get_file_size(self):
        if self.file:
            size = self.file.size
            if size < 1024:
                return f"{size} B"
            elif size < 1024 * 1024:
                return f"{size / 1024:.1f} KB"
            else:
                return f"{size / (1024 * 1024):.1f} MB"
        return "0 B"

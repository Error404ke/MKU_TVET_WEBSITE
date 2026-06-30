from django.urls import path
from . import views

app_name = 'courses'

urlpatterns = [
    path('', views.home, name='home'),
    path('grade/<slug:grade_slug>/', views.grade_programmes, name='grade_programmes'),
    path('department/<slug:department_slug>/', views.department_programmes, name='department_programmes'),
    path('programme/<slug:programme_slug>/', views.programme_detail, name='programme_detail'),
    path('gallery/', views.gallery, name='gallery'),
    path('gallery/<slug:category_slug>/', views.gallery_category, name='gallery_category'),
    path('updates/', views.updates, name='updates'),
    path('updates/<slug:slug>/', views.update_detail, name='update_detail'),
    path('prospectus/', views.prospectus_list, name='prospectus_list'),
    path('prospectus/download/<int:id>/', views.download_prospectus, name='download_prospectus'),
    path('contact/', views.contact, name='contact'),
]

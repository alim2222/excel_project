"""
URL configuration for excel_projcet project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from excel_projcet import views
from django.urls import path
from . import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('mult_exel_data_insert/', views.mult_exel_data_insert, name='mult_exel_data_insert'),
    path('confirm/<int:file_id>/', views.confirm_file, name='confirm_file'),
    path('delete/<int:file_id>/', views.delete_file, name='delete_file'),
    path('edit/<int:file_id>/', views.edit_file, name='edit_file'),
    path('home', views.home, name='home'),  
    path('course/', views.course, name='course'), 
    path('excel-entry/', views.excel_entry, name='excel_entry'),  
    path('published/', views.published, name='published'),  
    path('analyzer/', views.analyzer, name='analyzer'),
    # path('dashboard/home/', views.dashboard_home, name='dashboard_home'), 
   
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
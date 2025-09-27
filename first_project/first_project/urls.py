"""first_project URL Configuration"""
from django.contrib import admin
from django.urls import path, include

# Импортируем все необходимые view-функции
from app.views import home_view, time_view, workdir_view

urlpatterns = [
    path('', home_view, name='home'),
    # Раскомментируем и исправим следующие строки:
    path('current_time/', time_view, name='time'),
    path('workdir/', workdir_view, name='workdir'),
    path('admin/', admin.site.urls),
]

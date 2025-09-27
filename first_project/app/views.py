from django.http import HttpResponse
from django.shortcuts import render, reverse
import os
from datetime import datetime

def home_view(request):
    template_name = 'app/home.html'
    # Используем функцию reverse для генерации URL по именам
    pages = {
        'Главная страница': reverse('home'),
        'Показать текущее время': reverse('time'),  # имя 'time' из urls.py
        'Показать содержимое рабочей директории': reverse('workdir')  # имя 'workdir'
    }
    
    # context и параметры render менять не нужно
    context = {
        'pages': pages
    }
    return render(request, template_name, context)

def time_view(request):
    # Получаем текущее время
    current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    msg = f'Текущее время: {current_time}'
    return HttpResponse(msg)

def workdir_view(request):
    # Получаем список файлов в текущей рабочей директории
    files_list = os.listdir('.')
    
    # Форматируем вывод в виде HTML списка
    files_html = '<h1>Содержимое рабочей директории:</h1><ul>'
    for file in files_list:
        files_html += f'<li>{file}</li>'
    files_html += '</ul>'
    
    return HttpResponse(files_html)
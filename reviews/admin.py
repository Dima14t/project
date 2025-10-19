"""
@file: admin.py
@description: Настройка админ-панели для моделей отзывов
@dependencies: models.Reviews, models.ReviewResponse
@created: 2024
"""

from django.contrib import admin
from .models import Reviews, ReviewResponse


# Настройка отображения модели Reviews в админ-панели
@admin.register(Reviews)
class ReviewsAdmin(admin.ModelAdmin):
    """
    Кастомная админ-панель для модели Reviews
    """
    # Поля, которые отображаются в списке отзывов
    list_display = ('id', 'user', 'rating', 'is_published', 'date_writing')
    
    # Поля, по которым можно фильтровать
    list_filter = ('is_published', 'rating', 'date_writing')
    
    # Поля, по которым можно искать
    search_fields = ('review', 'user__username')
    
    # Поля, которые можно редактировать прямо из списка
    list_editable = ('is_published',)
    
    # Сортировка по умолчанию (новые первые)
    ordering = ('-date_writing',)
    
    # Поля только для чтения (автоматически заполняемые)
    readonly_fields = ('date_writing',)
    
    # Группировка полей в форме редактирования
    fieldsets = (
        ('Основная информация', {
            'fields': ('user', 'review', 'rating')
        }),
        ('Модерация', {
            'fields': ('is_published',)
        }),
        ('Служебная информация', {
            'fields': ('date_writing',),
            'classes': ('collapse',)  # Секция свернута по умолчанию
        }),
    )


# Настройка отображения модели ReviewResponse в админ-панели
@admin.register(ReviewResponse)
class ReviewResponseAdmin(admin.ModelAdmin):
    """
    Кастомная админ-панель для модели ReviewResponse
    """
    # Поля, которые отображаются в списке ответов
    list_display = ('id', 'review', 'user', 'is_published', 'created_at')
    
    # Поля, по которым можно фильтровать
    list_filter = ('is_published', 'created_at')
    
    # Поля, по которым можно искать
    search_fields = ('response_text', 'user__username', 'review__review')
    
    # Поля, которые можно редактировать прямо из списка
    list_editable = ('is_published',)
    
    # Сортировка по умолчанию (новые первые)
    ordering = ('-created_at',)
    
    # Поля только для чтения
    readonly_fields = ('created_at',)
    
    # Группировка полей в форме редактирования
    fieldsets = (
        ('Основная информация', {
            'fields': ('review', 'user', 'response_text')
        }),
        ('Модерация', {
            'fields': ('is_published',)
        }),
        ('Служебная информация', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )

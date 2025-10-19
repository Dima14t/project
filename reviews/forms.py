"""
@file: forms.py
@description: Формы для системы отзывов (только для авторизованных пользователей)
@dependencies: models.Reviews, models.ReviewResponse
@created: 2024
"""

from django.forms import ModelForm
from .models import Reviews, ReviewResponse
from django import forms


class ReviewForm(forms.ModelForm):
    """
    Форма для создания отзыва авторизованным пользователем
    Поле 'user' будет заполняться автоматически во view
    """
    class Meta:
        model = Reviews  # Модель, с которой работает форма
        # ВАЖНО: 'reviewer' и 'user' НЕ включены в поля формы
        # 'user' будет заполнен автоматически из request.user во view
        fields = ['review', 'rating']
        # Виджеты для кастомизации отображения полей
        widgets = {
            # Текстовое поле для отзыва с 4 строками
            'review': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Ваш отзыв...',
                'class': 'form-control'  # Bootstrap класс
            }),
            # Радио-кнопки для выбора оценки
            'rating': forms.RadioSelect(attrs={
                'class': 'form-check-input'  # Bootstrap класс
            }),
        }


class ReviewResponseForm(forms.ModelForm):
    """
    Форма для создания ответа на отзыв авторизованным пользователем
    Поле 'user' будет заполняться автоматически во view
    """
    class Meta:
        model = ReviewResponse  # Модель, с которой работает форма
        # ВАЖНО: 'author' и 'user' НЕ включены в поля формы
        # 'user' будет заполнен автоматически из request.user во view
        fields = ['response_text']
        # Виджеты для кастомизации отображения полей
        widgets = {
            # Текстовое поле для ответа с 3 строками
            'response_text': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Ваш ответ на отзыв...',
                'class': 'form-control'  # Bootstrap класс
            }),
        }

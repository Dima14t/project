"""
@file: views.py
@description: Представления для системы отзывов с обязательной авторизацией
@dependencies: models.Reviews, models.ReviewResponse, forms
@created: 2024
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages  # Для отображения сообщений пользователю
from django.contrib.auth.decorators import login_required  # Декоратор для защиты view
from .models import Reviews, ReviewResponse
from .forms import ReviewForm, ReviewResponseForm


@login_required(login_url='loginuser')  # Требуется авторизация, иначе редирект на loginuser
def reviews(request):
    """
    Представление для страницы отзывов
    Доступно только авторизованным пользователям
    """
    
    # Обработка POST-запроса с отправкой основного отзыва
    if request.method == 'POST' and 'review_submit' in request.POST:
        # Создаем форму с данными из POST-запроса
        form = ReviewForm(request.POST)
        
        # Валидация формы
        if form.is_valid():
            # Сохраняем форму, но НЕ записываем в БД (commit=False)
            review = form.save(commit=False)
            
            # ВАЖНО: Автоматически привязываем отзыв к текущему пользователю
            review.user = request.user
            
            # Устанавливаем флаг публикации (True - сразу публикуется, False - на модерацию)
            review.is_published = True
            
            # Теперь сохраняем в БД
            review.save()
            
            # Сообщение об успехе
            messages.success(request, 'Ваш отзыв успешно добавлен!')
            
            # Редирект на ту же страницу (PRG паттерн - Post/Redirect/Get)
            return redirect('reviews')

    # Обработка POST-запроса с отправкой ответа на отзыв
    elif request.method == 'POST' and 'response_submit' in request.POST:
        # Создаем форму с данными из POST-запроса
        response_form = ReviewResponseForm(request.POST)
        
        # Валидация формы
        if response_form.is_valid():
            # Получаем ID отзыва из скрытого поля формы
            review_id = request.POST.get('review_id')
            
            # Получаем отзыв или возвращаем 404 если не найден/не опубликован
            review = get_object_or_404(Reviews, id=review_id, is_published=True)
            
            # Сохраняем форму, но НЕ записываем в БД (commit=False)
            response = response_form.save(commit=False)
            
            # Привязываем ответ к отзыву
            response.review = review
            
            # ВАЖНО: Автоматически привязываем ответ к текущему пользователю
            response.user = request.user
            
            # Устанавливаем флаг публикации
            response.is_published = True
            
            # Теперь сохраняем в БД
            response.save()
            
            # Сообщение об успехе
            messages.success(request, 'Ваш ответ успешно добавлен!')
            
            # Редирект на ту же страницу
            return redirect('reviews')

    # Если GET-запрос - инициализируем пустые формы
    review_form = ReviewForm()
    response_form = ReviewResponseForm()

    # Загрузка всех опубликованных отзывов с ответами
    # prefetch_related оптимизирует запрос (один запрос для отзывов + один для всех ответов)
    reviews = Reviews.objects.filter(is_published=True).prefetch_related(
        'responses'  # Подгружаем связанные ответы
    ).order_by('-date_writing')  # Сортировка по дате (новые первые)

    # Рендерим шаблон с данными
    return render(request, 'reviews/reviews.html', {
        'rev': reviews,  # Список отзывов
        'review_form': review_form,  # Форма для нового отзыва
        'response_form': response_form,  # Форма для ответа
    })
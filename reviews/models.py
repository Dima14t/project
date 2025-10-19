"""
@file: models.py
@description: Модели для системы отзывов с привязкой к авторизованным пользователям
@dependencies: django.contrib.auth.models.User
@created: 2024
"""

from django.db import models
from django.contrib.auth.models import User  # Импортируем модель пользователя Django


class Reviews(models.Model):
    """
    Модель для хранения отзывов от авторизованных пользователей
    """
    
    # Варианты оценок для отзыва (от 1 до 5)
    RATING_CHOICES = (
        ('1', "Плохо"),
        ('2', "Не очень"),
        ('3', "Удовлетворительно"),
        ('4', "Хорошо"),
        ('5', "Отлично"),
    )
    
    # Текст отзыва (без ограничения длины)
    review = models.TextField()
    
    # НОВОЕ ПОЛЕ: Связь с пользователем, который оставил отзыв
    # on_delete=models.CASCADE - при удалении пользователя удаляются его отзывы
    # related_name='reviews' - позволяет получить все отзывы пользователя через user.reviews.all()
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='reviews',
        verbose_name='Автор отзыва'
    )
    
    # УСТАРЕВШЕЕ ПОЛЕ: Оставлено для совместимости со старыми данными
    # null=True, blank=True - поле необязательное
    reviewer = models.CharField(max_length=250, null=True, blank=True)
    
    # Оценка от 1 до 5 (CharField для использования с choices)
    rating = models.CharField(max_length=1, choices=RATING_CHOICES)
    
    # Флаг публикации отзыва (для модерации)
    is_published = models.BooleanField(default=False)
    
    # Дата и время создания отзыва (проставляется автоматически)
    date_writing = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """
        Строковое представление отзыва для админ-панели
        """
        # Берем имя пользователя из связанного аккаунта
        return f"Отзыв от {self.user.username} ({self.get_rating_display()})"
    
    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
        ordering = ['-date_writing']  # Сортировка по дате (новые первые)


class ReviewResponse(models.Model):
    """
    Модель для хранения ответов на отзывы от авторизованных пользователей
    """
    
    # Связь с отзывом, на который дается ответ
    # on_delete=models.CASCADE - при удалении отзыва удаляются все ответы
    # related_name='responses' - позволяет получить все ответы через review.responses.all()
    review = models.ForeignKey(
        Reviews,
        on_delete=models.CASCADE,
        related_name='responses',
        verbose_name='Отзыв'
    )
    
    # НОВОЕ ПОЛЕ: Связь с пользователем, который оставил ответ
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='review_responses',
        verbose_name='Автор ответа'
    )
    
    # УСТАРЕВШЕЕ ПОЛЕ: Оставлено для совместимости со старыми данными
    author = models.CharField(max_length=250, null=True, blank=True)
    
    # Текст ответа на отзыв
    response_text = models.TextField(verbose_name='Текст ответа')
    
    # Флаг публикации ответа (для модерации)
    is_published = models.BooleanField(default=False)
    
    # Дата и время создания ответа (проставляется автоматически)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """
        Строковое представление ответа для админ-панели
        """
        # Берем имя пользователя из связанного аккаунта
        return f"Ответ от {self.user.username} на отзыв от {self.review.user.username}"
    
    class Meta:
        verbose_name = 'Ответ на отзыв'
        verbose_name_plural = 'Ответы на отзывы'
        ordering = ['created_at']  # Сортировка по дате (старые первые)
